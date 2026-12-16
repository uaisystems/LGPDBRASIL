# Changelog

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/). Versões seguem [SemVer](https://semver.org/lang/pt-BR/).

## [1.0.0] — 2026-12-16

### Adicionado
- Skill `lgpd-brasil` no padrão Agent Skills (`SKILL.md`) com 5 modos: auditoria, implementação, verificação de PR, documentação e resposta a incidente.
- 13 referências: conceitos e princípios, bases legais, direitos do titular, segurança técnica, incidentes (Res. CD/ANPD 15/2024), IA e dados pessoais, cookies, crianças e ECA Digital (Lei 15.211/2025), transferência internacional (Res. CD/ANPD 19/2024), governança, sanções, checklist de auditoria (12 domínios) e falhas típicas de código gerado por IA.
- Texto integral da LGPD compilado até a Lei 15.352/2026 (ANPD como Agência Nacional de Proteção de Dados).
- 8 modelos: relatório de auditoria, política de privacidade, ROPA, RIPD (com seção de IA), LIA, DPA com operador, plano de resposta a incidentes, política de uso de IA.
- Scanner `lgpd_scan.py` (Python, sem dependências) com saída Markdown/JSON e modo CI (`--fail-on`).
- Instaladores `install.sh` e `install.ps1` (Claude Code, Codex, Cursor, Copilot, Gemini CLI, OpenCode, destino personalizado, nível usuário ou projeto).
- Manifesto de plugin/marketplace do Claude Code e metadados para Codex (`agents/openai.yaml`).
- Adaptador para ferramentas sem suporte a skills (`adapters/AGENTS-snippet.md`).
