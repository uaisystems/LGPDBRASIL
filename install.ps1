<#
.SYNOPSIS
  Instalador da skill lgpd-brasil para Windows (PowerShell 5.1+ ou PowerShell 7).

.EXAMPLE
  .\install.ps1                          # instala em todos os agentes detectados (nível usuário)
  .\install.ps1 -Target claude           # só Claude Code
  .\install.ps1 -Target codex,cursor     # vários
  .\install.ps1 -Target all              # todos os destinos conhecidos
  .\install.ps1 -Project                 # instala no projeto atual (.claude\skills, .agents\skills, ...)
  .\install.ps1 -Dest C:\caminho\skills  # destino personalizado
  .\install.ps1 -Uninstall               # remove

  Remoto (sem clonar):
  irm https://raw.githubusercontent.com/uaisystems/LGPDBRASIL/main/install.ps1 | iex
  (para passar parâmetros remotamente:)
  & ([scriptblock]::Create((irm https://raw.githubusercontent.com/uaisystems/LGPDBRASIL/main/install.ps1))) -Target claude

  Se a execução de scripts estiver bloqueada:
  powershell -ExecutionPolicy Bypass -File .\install.ps1
#>
[CmdletBinding()]
param(
  [string[]]$Target,
  [switch]$Project,
  [string]$Dest,
  [switch]$Uninstall
)

$ErrorActionPreference = 'Stop'
$Skill   = 'lgpd-brasil'
$RepoUrl = 'https://github.com/uaisystems/LGPDBRASIL.git'
$ZipUrl  = 'https://github.com/uaisystems/LGPDBRASIL/archive/refs/heads/main.zip'
$All     = @('claude','codex','gemini','cursor','copilot','opencode')

# 1) Localiza a pasta da skill (repo local, git clone ou download zip)
$ScriptDir = if ($PSScriptRoot) { $PSScriptRoot } else { (Get-Location).Path }
$Src = Join-Path $ScriptDir "skills\$Skill"
$Tmp = $null
if (-not (Test-Path (Join-Path $Src 'SKILL.md')) -and -not $Uninstall) {
  $Tmp = Join-Path ([IO.Path]::GetTempPath()) ("lgpd-brasil-" + [guid]::NewGuid().ToString('N'))
  New-Item -ItemType Directory -Force -Path $Tmp | Out-Null
  if (Get-Command git -ErrorAction SilentlyContinue) {
    Write-Host "-> Baixando $RepoUrl ..."
    git clone --depth 1 -q $RepoUrl (Join-Path $Tmp 'repo')
    $Src = Join-Path $Tmp "repo\skills\$Skill"
  } else {
    Write-Host "-> Baixando zip do repositório ..."
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    $zip = Join-Path $Tmp 'repo.zip'
    Invoke-WebRequest -Uri $ZipUrl -OutFile $zip -UseBasicParsing
    Expand-Archive -Path $zip -DestinationPath $Tmp -Force
    $Src = Join-Path $Tmp "LGPDBRASIL-main\skills\$Skill"
  }
  if (-not (Test-Path (Join-Path $Src 'SKILL.md'))) { throw "Não encontrei skills\$Skill\SKILL.md no download." }
}

try {
  # 2) Destinos
  $H = $HOME
  $CodexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $H '.codex' }
  $ConfigHome = if ($env:XDG_CONFIG_HOME) { $env:XDG_CONFIG_HOME } else { Join-Path $H '.config' }

  function Get-UserDirs([string]$t) {
    switch ($t) {
      'claude'   { @(Join-Path $H '.claude\skills') }
      'codex'    { @((Join-Path $CodexHome 'skills'), (Join-Path $H '.agents\skills')) }
      'gemini'   { @(Join-Path $H '.gemini\skills') }
      'cursor'   { @(Join-Path $H '.cursor\skills') }
      'copilot'  { @(Join-Path $H '.copilot\skills') }
      'opencode' { @(Join-Path $ConfigHome 'opencode\skills') }
    }
  }
  function Get-ProjectDirs([string]$t) {
    $p = (Get-Location).Path
    switch ($t) {
      'claude'   { @(Join-Path $p '.claude\skills') }
      'codex'    { @(Join-Path $p '.agents\skills') }
      'gemini'   { @(Join-Path $p '.gemini\skills') }
      'cursor'   { @(Join-Path $p '.cursor\skills') }
      'copilot'  { @(Join-Path $p '.github\skills') }
      'opencode' { @(Join-Path $p '.opencode\skills') }
    }
  }
  function Test-Detected([string]$t) {
    switch ($t) {
      'claude'   { (Test-Path (Join-Path $H '.claude')) -or [bool](Get-Command claude -ErrorAction SilentlyContinue) }
      'codex'    { (Test-Path $CodexHome) -or [bool](Get-Command codex -ErrorAction SilentlyContinue) }
      'gemini'   { (Test-Path (Join-Path $H '.gemini')) -or [bool](Get-Command gemini -ErrorAction SilentlyContinue) }
      'cursor'   { Test-Path (Join-Path $H '.cursor') }
      'copilot'  { Test-Path (Join-Path $H '.copilot') }
      'opencode' { (Test-Path (Join-Path $ConfigHome 'opencode')) -or [bool](Get-Command opencode -ErrorAction SilentlyContinue) }
    }
  }

  # aceita -Target "a,b" ou -Target a,b
  $Targets = @()
  if ($Target) { foreach ($t in $Target) { $Targets += ($t -split ',') | ForEach-Object { $_.Trim().ToLower() } | Where-Object { $_ } } }
  if ($Targets.Count -eq 0) {
    if ($Project) { $Targets = @('claude','codex') }
    else {
      $Targets = @($All | Where-Object { Test-Detected $_ })
      if ($Targets.Count -eq 0) { $Targets = @('claude') }
    }
  } elseif ($Targets -contains 'all') { $Targets = $All }

  $Dirs = @()
  if ($Dest) { $Dirs = @($Dest) }
  else {
    foreach ($t in $Targets) {
      if ($All -notcontains $t) { throw "Destino desconhecido: $t (use: $($All -join ', '), all)" }
      if ($Project) { $Dirs += Get-ProjectDirs $t } else { $Dirs += Get-UserDirs $t }
    }
  }

  # 3) Instala/remove
  foreach ($base in $Dirs) {
    $dst = Join-Path $base $Skill
    if ($Uninstall) {
      if (Test-Path $dst) { Remove-Item -Recurse -Force -Confirm:$false $dst; Write-Host "OK removido: $dst" }
      continue
    }
    New-Item -ItemType Directory -Force -Path $base | Out-Null
    if (Test-Path $dst) { Remove-Item -Recurse -Force -Confirm:$false $dst }
    Copy-Item -Recurse -Force $Src $dst
    Write-Host "OK instalado: $dst"
  }

  if (-not $Uninstall) {
    Write-Host ""
    Write-Host "Pronto. Reinicie o agente e peça, por exemplo:"
    Write-Host '  "Faça uma auditoria LGPD deste projeto"'
    Write-Host 'Claude Code: /lgpd-brasil  |  Codex: $lgpd-brasil  |  outros: cite "skill lgpd-brasil".'
    if (-not (Get-Command python -ErrorAction SilentlyContinue) -and -not (Get-Command py -ErrorAction SilentlyContinue)) {
      Write-Host "Aviso: Python 3.8+ não encontrado - o scanner (scripts\lgpd_scan.py) não vai rodar; a skill funciona sem ele."
    }
  }
}
finally {
  if ($Tmp -and (Test-Path $Tmp)) { Remove-Item -Recurse -Force -Confirm:$false $Tmp -ErrorAction SilentlyContinue }
}
