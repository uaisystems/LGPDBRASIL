---
name: lgpd-brasil
description: Auditoria, verificação e implementação de conformidade com a LGPD (Lei 13.709/2018, texto atualizado até a Lei 15.352/2026) em software — SaaS, sites, apps, APIs e sistemas com IA (LLMs, RAG, agentes, chatbots) ou gerados por IA (vibe coding). Use quando o usuário pedir auditoria LGPD, adequação à LGPD, privacidade, proteção de dados pessoais, dados sensíveis, consentimento, cookies, política de privacidade, direitos do titular (acesso, exclusão, portabilidade), ROPA/inventário de dados, RIPD/DPIA, encarregado/DPO, incidente ou vazamento de dados, transferência internacional, dados de crianças/ECA Digital, decisões automatizadas (art. 20), ou "meu sistema está de acordo com a LGPD?" — mesmo sem citar a sigla.
license: MIT
metadata:
  version: "1.0.0"
  language: pt-BR
  legal-baseline: "LGPD compilada até Lei 15.352/2026; regulamentos ANPD até dez/2026"
---

# LGPD Brasil — auditoria e implementação para software e IA

Skill para levar um sistema de "não sei se estou conforme" até "conforme, com evidência". Funciona em qualquer stack. Foco em sistemas **com IA** (usam LLMs) e sistemas **feitos com IA** (código gerado por agentes, que costuma vir com falhas típicas).

> **Aviso obrigatório:** esta skill produz análise técnica e rascunhos. Não é parecer jurídico. Sempre recomende revisão por advogado/encarregado (DPO) antes de publicar políticas, contratos ou comunicar incidentes à ANPD.

## Regras de ouro

1. **Evidência antes de conclusão.** Todo achado cita arquivo:linha, rota, tabela ou documento. Sem evidência → marque como "não verificado", nunca como conforme.
2. **Cite o artigo.** Cada achado aponta o dispositivo da LGPD ou norma da ANPD (ex.: `art. 46`, `Res. CD/ANPD 15/2024`). Texto integral em `references/lei-13709-texto-compilado.md` — use `grep` nele em vez de citar de memória.
3. **ANPD = Agência Nacional de Proteção de Dados** (Lei 15.352/2026, agência reguladora vinculada ao MJSP). Não use mais "Autoridade Nacional" em documentos novos.
4. **Não invente normas.** Itens marcados `[verificar]` em `references/fontes.md` têm status incerto; diga isso ao usuário.
5. **Nunca exponha dados pessoais reais** encontrados no código no relatório: mascare (`123.***.***-09`, `j***@dominio.com`).
6. **Mudanças destrutivas pedem confirmação** (migrations que apagam dados, rotinas de exclusão, alteração de retenção em produção).
7. **Minimização é a melhor correção.** Antes de proteger um dado, pergunte se ele precisa existir.

## Escolha o modo

| O usuário quer... | Modo | Vá para |
|---|---|---|
| Saber se está conforme / diagnóstico | **A — Auditoria** | Fluxo A |
| Corrigir / adequar / implementar | **B — Implementação** | Fluxo B |
| Revisar um PR, feature nova ou diff | **C — Verificação contínua** | Fluxo C |
| Gerar política, ROPA, RIPD, DPA, plano de incidente | **D — Documentação** | Fluxo D |
| Está com vazamento/incidente agora | **E — Incidente** | `references/05-incidentes.md` (prioridade máxima) |

Se não estiver claro, faça **uma** pergunta. Se houver incidente em curso, ignore o resto e vá para o modo E.

## Fluxo A — Auditoria

1. **Contexto (no máximo 5 perguntas, só o que o código não responde):** quem é o controlador; público (B2B/B2C, há menores?); países dos servidores e provedores de IA; porte (agente de pequeno porte? ver `references/10-governanca.md`); já existe encarregado/política?
2. **Descoberta automática:** rode o scanner (Python 3.8+, sem dependências):
   ```bash
   python <dir-da-skill>/scripts/lgpd_scan.py <raiz-do-projeto> --format md --out lgpd-scan.md
   ```
   Ele lista campos pessoais/sensíveis, PII em logs, chamadas a LLMs, rastreadores, segredos, criptografia fraca, cookies inseguros e sinais de direitos do titular. É **triagem**: confirme cada achado lendo o código. Falso positivo → descarte e diga por quê. Sem Python? Faça a mesma busca com grep usando os padrões de `references/13-padroes-codigo-ia.md`.
3. **Mapa de dados:** a partir de schemas/migrations/models/forms/APIs, monte o inventário (dado → finalidade → base legal → onde fica → com quem é compartilhado → retenção). Use `templates/ropa.md`.
4. **Aplique o checklist** `references/12-checklist-auditoria.md` (IDs por domínio: `GOV-01`, `SEG-04`, `IA-03`…). Para sistemas com IA, aplique também `references/06-ia-e-dados-pessoais.md`. Para código gerado por IA, aplique `references/13-padroes-codigo-ia.md`.
5. **Classifique** cada achado: `CRÍTICO`, `ALTO`, `MÉDIO`, `BAIXO`, `INFO` (critérios no checklist).
6. **Pontue** por domínio (0–100%) e classifique: Baixo (0–33), Moderado (34–66), Alto (67–100).
7. **Relatório:** preencha `templates/relatorio-auditoria.md`. Comece pelo resumo executivo e pelos 5 itens mais urgentes. Salve como `LGPD-AUDITORIA-<AAAA-MM-DD>.md` na raiz do projeto (ou onde o usuário pedir).
8. **Ofereça** o modo B para os itens críticos e altos.

## Fluxo B — Implementação

1. Parta do relatório (ou rode o Fluxo A resumido).
2. Ordem de correção: **segurança crítica → dados sensíveis/crianças → base legal e consentimento → direitos do titular → transparência (política/cookies) → governança (ROPA, RIPD, encarregado) → retenção e eliminação**.
3. Para cada item: mostre o plano curto, implemente seguindo o padrão do projeto, adicione teste quando houver suíte e registre no relatório (`Status: corrigido em <arquivo>`).
4. Padrões prontos por tema: `references/04-seguranca-tecnica.md` (criptografia, logs, acesso), `references/03-direitos-titular.md` (endpoints de acesso/exportação/exclusão), `references/07-cookies-rastreamento.md` (banner com bloqueio prévio), `references/06-ia-e-dados-pessoais.md` (redação de PII antes do LLM, retenção de prompts, opt-out de treino).
5. Não declare "conforme" sem rodar o scanner de novo e verificar os itens tocados.

## Fluxo C — Verificação contínua (PR/feature)

Para cada diff, responda:
- Coleta dado pessoal novo? Qual finalidade e base legal? Está no ROPA?
- Dado sensível (art. 5º, II) ou de criança/adolescente? → exige RIPD e cuidados extras.
- Vai para terceiro/LLM/exterior? → operador com contrato + transferência internacional (art. 33).
- Aparece em log, analytics, URL, mensagem de erro ou prompt?
- Tem controle de acesso por usuário/tenant (sem IDOR)?
- Entra nas rotinas de exportação e exclusão do titular?
- Retenção definida?

Saída: lista curta de bloqueadores + sugestões, cada uma com o artigo citado.

## Fluxo D — Documentação

Use os modelos em `templates/`. Preencha com o que foi encontrado no código; deixe `[PREENCHER]` onde só o negócio sabe. Nunca prometa na política algo que o sistema não faz (ex.: "excluímos em 24h" sem rotina implementada) — isso viola o princípio da transparência.

| Documento | Modelo | Base |
|---|---|---|
| Política de privacidade | `templates/politica-privacidade.md` | arts. 6º, VI; 9º; 18 |
| Inventário (ROPA) | `templates/ropa.md` | art. 37 |
| RIPD (relatório de impacto) | `templates/ripd.md` | arts. 5º, XVII; 10, §3º; 38 |
| Teste de legítimo interesse (LIA) | `templates/lia-legitimo-interesse.md` | art. 10; Guia ANPD 2024 |
| Contrato com operador (DPA) | `templates/dpa-operador.md` | arts. 37–39, 42 |
| Plano de resposta a incidentes | `templates/plano-resposta-incidente.md` | art. 48; Res. CD/ANPD 15/2024 |
| Política de uso de IA | `templates/politica-uso-ia.md` | arts. 6º, 20, 46 |

## Mapa de referências (carregue só o necessário)

| Arquivo | Quando ler |
|---|---|
| `references/01-conceitos-e-principios.md` | Definições, escopo, aplicação extraterritorial, os 10 princípios |
| `references/02-bases-legais.md` | Escolher/validar base legal (arts. 7º, 11, 14) |
| `references/03-direitos-titular.md` | Implementar arts. 18–20, prazos, endpoints |
| `references/04-seguranca-tecnica.md` | Controles técnicos dos arts. 46–49 |
| `references/05-incidentes.md` | Vazamento, prazo de 3 dias úteis, comunicação |
| `references/06-ia-e-dados-pessoais.md` | LLM, RAG, treino, agentes, decisões automatizadas, PL 2338 |
| `references/07-cookies-rastreamento.md` | Banner, pixels, analytics, SDKs |
| `references/08-criancas-eca-digital.md` | Menores, Lei 15.211/2025 (ECA Digital) |
| `references/09-transferencia-internacional.md` | Nuvem/LLM fora do Brasil, cláusulas-padrão |
| `references/10-governanca.md` | Encarregado, ROPA, RIPD, pequeno porte, programa |
| `references/11-sancoes-fiscalizacao.md` | Sanções, dosimetria, prioridades da ANPD |
| `references/12-checklist-auditoria.md` | Checklist completo com IDs e severidade |
| `references/13-padroes-codigo-ia.md` | Falhas típicas de código gerado por IA + o que buscar por stack |
| `references/fontes.md` | Fontes, datas e itens a verificar |
| `references/lei-13709-texto-compilado.md` | Texto integral da lei (busque com grep) |

## Formato de cada achado

```
[ALTO] SEG-04 — CPF gravado em log de aplicação
Evidência: src/api/users.ts:88  logger.info(`novo usuário ${user.cpf}`)
Norma: art. 46 (segurança); art. 6º, III (necessidade)
Risco: vazamento via ferramenta de logs (terceiro, possivelmente no exterior)
Correção: remover o CPF do log ou mascarar (maskCpf()); revisar retenção do provedor de logs
Esforço: ~15 min
```

## Encerramento

Ao terminar, diga em uma linha o que mudou (ex.: "12 achados, 3 críticos; relatório em LGPD-AUDITORIA-2026-12-16.md") e proponha **uma** próxima ação concreta.
