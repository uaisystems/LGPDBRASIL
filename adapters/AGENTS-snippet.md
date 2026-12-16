# Adaptador para agentes sem suporte a skills

Use quando a ferramenta não carrega a pasta `skills/` (ex.: versões antigas de agentes, Windsurf, Aider, Cline, Continue, Zed, Gemini CLI sem skills habilitadas).

## Passo 1 — copie a skill para dentro do projeto

```bash
# na raiz do SEU projeto
mkdir -p .agents/skills
cp -R /caminho/LGPDBRASIL/skills/lgpd-brasil .agents/skills/
```

## Passo 2 — cole o bloco abaixo no arquivo de instruções da ferramenta

| Ferramenta | Arquivo |
|---|---|
| Codex (fallback), Amp, Jules, Zed, OpenCode, Aider | `AGENTS.md` |
| Gemini CLI | `GEMINI.md` |
| Claude Code (fallback) | `CLAUDE.md` |
| Cursor (rules) | `.cursor/rules/lgpd.mdc` |
| Windsurf | `.windsurf/rules/lgpd.md` |
| GitHub Copilot | `.github/copilot-instructions.md` |
| Cline | `.clinerules/lgpd.md` |

```markdown
## LGPD (skill lgpd-brasil)

Quando a tarefa envolver LGPD, privacidade, dados pessoais, dados sensíveis, consentimento, cookies,
política de privacidade, direitos do titular, ROPA, RIPD, encarregado/DPO, incidente/vazamento,
transferência internacional, dados de crianças ou IA com dados pessoais:

1. Leia `.agents/skills/lgpd-brasil/SKILL.md` e siga o fluxo indicado (Auditoria, Implementação,
   Verificação de PR, Documentação ou Incidente).
2. Carregue apenas os arquivos de `references/` e `templates/` que o SKILL.md indicar.
3. Para triagem automática rode: `python .agents/skills/lgpd-brasil/scripts/lgpd_scan.py . --out lgpd-scan.md`
4. Cite artigo da LGPD/norma da ANPD em cada achado e mascare dados pessoais nas evidências.
5. A ANPD é a Agência Nacional de Proteção de Dados (Lei 15.352/2026). Análise técnica, não parecer jurídico.
```

Para Cursor, o arquivo `.mdc` precisa de cabeçalho:

```markdown
---
description: Conformidade LGPD (auditoria, implementação, documentação) — usar skill lgpd-brasil
alwaysApply: false
---
```
