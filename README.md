# LGPD Brasil — skill para agentes de IA

Skill de **auditoria, verificação e implementação da LGPD** (Lei 13.709/2018, texto atualizado até a **Lei 15.352/2026**) para **SaaS, sites, apps, APIs e sistemas com IA** — inclusive código gerado por IA.

Funciona no **Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI, OpenCode** e em qualquer agente que leia o padrão aberto de Agent Skills (`SKILL.md`). Para os demais, há um adaptador por `AGENTS.md`.

> ⚖️ A skill produz análise técnica e rascunhos de documentos. **Não é parecer jurídico.** Valide com o encarregado (DPO) e assessoria jurídica.

## Instalação rápida

**Claude Code (plugin):**
```
/plugin marketplace add uaisystems/LGPDBRASIL
/plugin install lgpd-brasil@lgpdbrasil
```

**Qualquer agente — Linux/macOS/WSL/Git Bash:**
```bash
git clone https://github.com/uaisystems/LGPDBRASIL.git
cd LGPDBRASIL && ./install.sh            # detecta os agentes instalados
```

**Windows (PowerShell):**
```powershell
git clone https://github.com/uaisystems/LGPDBRASIL.git
cd LGPDBRASIL; powershell -ExecutionPolicy Bypass -File .\install.ps1
```

**Via `npx skills` (Vercel skills CLI):**
```bash
npx skills add uaisystems/LGPDBRASIL
```

Detalhes por ferramenta, instalação por projeto, atualização e remoção: **[docs/INSTALACAO.md](docs/INSTALACAO.md)**.

## Como usar

Peça em linguagem natural dentro do seu projeto:

| Você quer | Peça |
|---|---|
| Diagnóstico completo | "Faça uma auditoria LGPD deste projeto" |
| Corrigir | "Implemente as correções críticas e altas do relatório LGPD" |
| Revisar uma mudança | "Revise este PR quanto à LGPD" |
| Documentos | "Gere a política de privacidade / ROPA / RIPD a partir do código" |
| IA | "Audite nosso chatbot/RAG quanto à LGPD" |
| Incidente | "Vazou a tabela de usuários, o que faço agora?" |

Invocação direta: `/lgpd-brasil` (Claude Code) · `$lgpd-brasil` (Codex).

Guia completo com exemplos, scanner e CI: **[docs/USO.md](docs/USO.md)**.

## O que a skill entrega

- **5 modos:** Auditoria · Implementação · Verificação de PR · Documentação · Resposta a incidente.
- **Checklist com 97 itens** em 12 domínios (governança, base legal, transparência, consentimento/cookies, direitos, segurança, incidentes, retenção, terceiros/transferência, **IA**, **crianças/ECA Digital**, ciclo de desenvolvimento), com artigo da lei e severidade.
- **Scanner automático** (`lgpd_scan.py`, Python sem dependências): campos pessoais e sensíveis, PII em logs, segredos, chaves de LLM no frontend, Supabase sem RLS, Firebase aberto, rastreadores sem consentimento, criptografia fraca, CPFs reais em fixtures, RAG sem filtro por tenant. Saída em Markdown/JSON e modo CI (`--fail-on`).
- **Foco em IA:** provedores de LLM, retenção de prompts, treino com dados de clientes, RAG multi-tenant, agentes, decisões automatizadas (art. 20), PL 2338/2023.
- **Falhas típicas de código gerado por IA** (Lovable, Bolt, v0, Cursor, Claude Code, Codex…).
- **Modelos:** relatório de auditoria, política de privacidade, ROPA, RIPD (com seção de IA), teste de legítimo interesse, DPA com operador, plano de resposta a incidentes, política interna de uso de IA.
- **Texto integral da LGPD** compilado até 2026 para citações exatas.

## Estrutura

```
LGPDBRASIL/
├── .claude-plugin/          # manifesto de plugin/marketplace do Claude Code
├── skills/lgpd-brasil/      # A SKILL (padrão Agent Skills)
│   ├── SKILL.md             # instruções principais e fluxos
│   ├── references/          # lei, bases legais, direitos, segurança, IA, cookies, ECA Digital...
│   ├── templates/           # documentos prontos para preencher
│   ├── scripts/lgpd_scan.py # scanner estático
│   └── agents/openai.yaml   # metadados para o Codex
├── adapters/AGENTS-snippet.md  # para ferramentas sem suporte a skills
├── docs/                    # instalação e uso
├── install.sh / install.ps1 # instaladores
└── CHANGELOG.md
```

## Base normativa (data-base 16/12/2026)

LGPD compilada (Leis 13.853/2019, 14.010/2020, 14.460/2022, 15.352/2026) · Res. CD/ANPD 1/2021, 2/2022, 4/2023, 15/2024, 18/2024, 19/2024, 23/2024 · Enunciado CD/ANPD 1/2023 · Guias da ANPD (cookies, legítimo interesse, segurança para pequeno porte) · Lei 15.211/2025 (ECA Digital) · Marco Civil · CDC. Itens com status incerto estão marcados `[verificar]` em [`references/fontes.md`](skills/lgpd-brasil/references/fontes.md).

## Contribuindo

Issues e PRs são bem-vindos — principalmente atualizações regulatórias da ANPD, novos padrões para o scanner e modelos setoriais (saúde, educação, fintech). Ao mudar uma norma, atualize `references/fontes.md` e o `CHANGELOG.md`.

## Licença

[MIT](LICENSE). O texto da lei é de domínio público (Lei 9.610/1998, art. 8º, IV).
