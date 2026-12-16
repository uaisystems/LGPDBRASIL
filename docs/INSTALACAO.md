# Instalação

Requisitos: nenhum para a skill. **Python 3.8+** opcional, para o scanner automático. **git** recomendado.

A skill segue o padrão aberto **Agent Skills** (pasta com `SKILL.md` + `references/`, `templates/`, `scripts/`). Instalar = colocar a pasta `skills/lgpd-brasil` no diretório de skills do seu agente.

## 1. Instalador automático (recomendado)

```bash
git clone https://github.com/uaisystems/LGPDBRASIL.git
cd LGPDBRASIL
./install.sh                         # Linux/macOS/WSL/Git Bash
```

```powershell
git clone https://github.com/uaisystems/LGPDBRASIL.git
cd LGPDBRASIL
powershell -ExecutionPolicy Bypass -File .\install.ps1   # Windows
```

Sem argumentos, o instalador detecta quais agentes existem na máquina e instala em todos (nível usuário).

| Opção (bash / PowerShell) | Efeito |
|---|---|
| `--target claude` / `-Target claude` | só um agente (`claude`, `codex`, `gemini`, `cursor`, `copilot`, `opencode`, `all`; vários separados por vírgula) |
| `--project` / `-Project` | instala no projeto atual (pasta onde você está) em vez do usuário |
| `--dest <pasta>` / `-Dest <pasta>` | pasta de skills personalizada |
| `--link` (só bash) | cria symlink — `git pull` no repo atualiza a skill |
| `--uninstall` / `-Uninstall` | remove dos destinos selecionados |

Instalação remota sem clonar:

```bash
curl -fsSL https://raw.githubusercontent.com/uaisystems/LGPDBRASIL/main/install.sh | bash -s -- --target claude
```

```powershell
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/uaisystems/LGPDBRASIL/main/install.ps1))) -Target claude
```

> Boa prática: leia o script antes de executar comandos `curl | bash` ou `irm | iex`.

## 2. Por ferramenta (manual)

Copie a pasta `skills/lgpd-brasil` para o destino da tabela. Nível **usuário** vale para todos os projetos; nível **projeto** vai junto com o repositório (bom para times).

| Ferramenta | Usuário | Projeto | Como chamar |
|---|---|---|---|
| **Claude Code** | `~/.claude/skills/lgpd-brasil` | `.claude/skills/lgpd-brasil` | automático, ou `/lgpd-brasil` |
| **Codex (CLI/IDE)** | `~/.codex/skills/lgpd-brasil` e/ou `~/.agents/skills/lgpd-brasil` | `.agents/skills/lgpd-brasil` | automático, `$lgpd-brasil` ou `/skills` |
| **GitHub Copilot** (agente/CLI) | `~/.copilot/skills/lgpd-brasil` | `.github/skills/lgpd-brasil` | automático |
| **Cursor** | `~/.cursor/skills/lgpd-brasil` | `.cursor/skills/lgpd-brasil` | automático ou `/lgpd-brasil` |
| **Gemini CLI** | `~/.gemini/skills/lgpd-brasil` | `.gemini/skills/lgpd-brasil` | automático (habilite skills se a sua versão exigir) |
| **OpenCode** | `~/.config/opencode/skills/lgpd-brasil` | `.opencode/skills/lgpd-brasil` | automático |
| **Outras** (Windsurf, Cline, Aider, Zed, Continue…) | — | `.agents/skills/lgpd-brasil` + adaptador | ver seção 4 |

No Windows, `~` = `C:\Users\<você>`.

Os caminhos de skills mudam entre versões das ferramentas. Se a skill não aparecer, confira na documentação do agente qual pasta ele lê e use `--dest`.

### Claude Code — via plugin (marketplace)

```
/plugin marketplace add uaisystems/LGPDBRASIL
/plugin install lgpd-brasil@lgpdbrasil
```

A skill fica disponível como `lgpd-brasil:lgpd-brasil` (plugins usam o nome do plugin como prefixo). Atualize com `/plugin marketplace update lgpdbrasil`.

### npx skills (Vercel skills CLI)

```bash
npx skills add uaisystems/LGPDBRASIL           # pergunta para quais agentes instalar
npx skills add uaisystems/LGPDBRASIL -g        # nível usuário (global)
```

## 3. Verificar se instalou

1. Reinicie o agente (as skills são lidas na inicialização).
2. Pergunte: **"Quais skills você tem disponíveis?"** — deve listar `lgpd-brasil`.
3. Teste: **"Use a skill lgpd-brasil e me diga em que modos ela funciona."**
4. Scanner (opcional):
   ```bash
   python ~/.claude/skills/lgpd-brasil/scripts/lgpd_scan.py --version
   ```

## 4. Ferramentas sem suporte a skills

Copie a pasta para `.agents/skills/lgpd-brasil` no projeto e cole o bloco de [`adapters/AGENTS-snippet.md`](../adapters/AGENTS-snippet.md) no arquivo de instruções da ferramenta (`AGENTS.md`, `GEMINI.md`, `.cursor/rules/*.mdc`, `.windsurf/rules/*.md`, `.github/copilot-instructions.md`, `.clinerules/`).

## 5. Atualizar

- Clone + `--link`: `git pull` no repositório.
- Cópia: `git pull` e rode o instalador de novo (ele substitui a versão anterior).
- Plugin Claude Code: `/plugin marketplace update lgpdbrasil`.
- npx: `npx skills update`.

## 6. Remover

```bash
./install.sh --uninstall --target all
```
```powershell
.\install.ps1 -Uninstall -Target all
```
Plugin: `/plugin uninstall lgpd-brasil@lgpdbrasil`.

## Problemas comuns

| Sintoma | Causa provável | Solução |
|---|---|---|
| Agente não vê a skill | pasta errada ou agente não reiniciado | confira a tabela; reinicie; use `--dest` |
| `SKILL.md` aparece mas não ativa sozinha | descrição não casou com o pedido | cite "LGPD" no pedido ou chame `/lgpd-brasil` / `$lgpd-brasil` |
| `python` não encontrado | Python ausente | instale Python 3.8+ ou deixe o agente usar grep (a skill tem fallback) |
| PowerShell bloqueia o script | ExecutionPolicy | `powershell -ExecutionPolicy Bypass -File .\install.ps1` |
| Acentos estranhos no terminal do Windows | código de página | `chcp 65001` antes de rodar |
