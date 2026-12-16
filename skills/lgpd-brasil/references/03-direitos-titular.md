# 03 — Direitos do titular (arts. 17 a 22) e como implementar

## Os direitos (art. 18)

| Inciso | Direito | Implementação mínima em software |
|---|---|---|
| I | Confirmação da existência de tratamento | resposta "sim, tratamos seus dados" + categorias |
| II | Acesso aos dados | tela "Meus dados" e/ou exportação completa |
| III | Correção de dados incompletos, inexatos ou desatualizados | edição de perfil; canal para corrigir dados não editáveis |
| IV | Anonimização, bloqueio ou eliminação de dados desnecessários, excessivos ou tratados em desconformidade | rotina de bloqueio (flag) e eliminação por categoria |
| V | Portabilidade a outro fornecedor, mediante requisição expressa (conforme regulamentação da ANPD; observados segredos comercial e industrial) | exportação em formato estruturado e interoperável (JSON/CSV) |
| VI | Eliminação dos dados tratados com consentimento (salvo art. 16) | "Excluir minha conta" com efeito real |
| VII | Informação sobre entidades públicas e privadas com quem houve uso compartilhado | lista de operadores/parceiros (na política + resposta individual) |
| VIII | Informação sobre a possibilidade de não consentir e consequências da negativa | texto ao lado de cada pedido de consentimento |
| IX | Revogação do consentimento (art. 8º, §5º) | toggles na área logada, efeito imediato |
| §2º | **Oposição** a tratamento baseado em hipótese que dispensa consentimento, em caso de descumprimento da lei | canal para oposição (ex.: a legítimo interesse) e análise registrada |
| art. 20 | **Revisão de decisões automatizadas** + explicação dos critérios | ver seção própria abaixo |

Outros pontos do art. 18:
- §3º: exercidos por requerimento expresso do titular **ou representante legalmente constituído**.
- §4º: se não puder atender de imediato, responder dizendo que não é agente de tratamento (indicando, sempre que possível, quem é) **ou** as razões de fato/direito que impedem.
- §5º: **sem custos** para o titular.
- §6º: informar **imediatamente** os agentes com quem compartilhou sobre correção, eliminação, anonimização ou bloqueio, para que repitam o procedimento (salvo impossibilidade comprovada ou esforço desproporcional). Em software: propagar para operadores (CRM, e-mail marketing, analytics, provedores de IA com retenção).
- §7º: portabilidade não inclui dados já anonimizados pelo controlador.
- §1º e §8º: titular pode peticionar à ANPD e a órgãos de defesa do consumidor (Procon).
- Art. 21: dados do exercício de direitos **não podem ser usados em prejuízo do titular** (ex.: não marcar como "cliente problemático" quem pediu exclusão).

## Prazos (art. 19)

| Pedido | Prazo |
|---|---|
| Confirmação ou acesso em **formato simplificado** | **imediatamente** |
| Declaração **clara e completa** (origem, inexistência de registro, critérios, finalidade) | **até 15 dias** da data do requerimento |
| Demais direitos (correção, eliminação, portabilidade etc.) | "prazos e termos previstos em regulamento" (art. 18, §5º). Sem regulamento geral específico na data-base desta skill `[verificar]`: adote **15 dias** como prática segura |
| Agentes de pequeno porte (Res. CD/ANPD 2/2022) | prazos em dobro em relação aos titulares, nos termos da resolução |

- Dados devem ser armazenados em formato que favoreça o acesso (art. 19, §1º).
- Entrega por meio eletrônico seguro e idôneo ou impresso, a critério do titular (§2º).
- Se a base é consentimento ou contrato: o titular pode pedir **cópia eletrônica integral** em formato que permita uso subsequente (§3º).

## Arquitetura recomendada — serviço de DSR (Data Subject Request)

```
[Canal]  formulário/área logada/e-mail do encarregado
   ↓
[Verificação de identidade]  sessão ativa, ou desafio por e-mail/telefone já cadastrado
                             (não pedir mais dados do que já existem; documento só se indispensável)
   ↓
[Registro do pedido]  dsr_requests (tipo, status, prazos, evidências)  ← prova de atendimento
   ↓
[Orquestrador]  dispara jobs por sistema: banco, storage, busca, vetores, logs, analytics, operadores
   ↓
[Resposta]  entrega segura (link expirável, autenticado) + registro de conclusão
```

Tabela de controle:

```sql
CREATE TABLE dsr_requests (
  id            UUID PRIMARY KEY,
  subject_id    UUID,                 -- pode ser nulo se o titular não tem conta
  contact       TEXT NOT NULL,        -- canal de resposta
  type          TEXT NOT NULL CHECK (type IN
                ('confirm','access','correct','anonymize','block','delete',
                 'portability','sharing_info','revoke_consent','oppose','review_automated')),
  status        TEXT NOT NULL DEFAULT 'received',   -- received|verifying|in_progress|done|denied
  denial_reason TEXT,                 -- art. 18, §4º, II — fundamentação obrigatória
  received_at   TIMESTAMPTZ NOT NULL DEFAULT now(),
  due_at        TIMESTAMPTZ NOT NULL, -- received_at + 15 dias (ou regra aplicável)
  completed_at  TIMESTAMPTZ,
  evidence      JSONB                 -- ids de jobs, sistemas atingidos
);
```

Rotas típicas (adapte ao framework):

```
GET    /api/me/data              → acesso simplificado (imediato)
POST   /api/me/data/export       → gera exportação completa (assíncrona), notifica por e-mail
PATCH  /api/me                   → correção
POST   /api/me/consents/:purpose → conceder/revogar
POST   /api/me/objection         → oposição (art. 18, §2º)
POST   /api/me/decisions/:id/review → revisão de decisão automatizada (art. 20)
DELETE /api/me                   → exclusão (com confirmação e janela de arrependimento opcional)
```

Todas exigem autenticação e checagem de que `subject_id == usuário da sessão` (evitar IDOR).

### Exportação (acesso/portabilidade)

- Incluir **todas** as fontes: tabelas principais, anexos/arquivos, histórico de conversas com IA, preferências, consentimentos, dados inferidos/perfis e logs associados ao usuário quando razoável.
- Formato: JSON estruturado + CSV por entidade; README explicando os campos.
- Entrega: link assinado com expiração curta (24–72h) e login obrigatório; nunca anexo de e-mail sem criptografia.
- Omitir dados de **terceiros** (ex.: mensagens de outras pessoas) e segredos comercial/industrial — registrar o que foi omitido e por quê.

### Exclusão — checklist "excluir minha conta" de verdade

- [ ] Banco principal (hard delete ou anonimização irreversível)
- [ ] Arquivos (S3/Storage/CDN), incluindo variações (thumbnails)
- [ ] Índices de busca (Elastic, Algolia, Typesense, Meilisearch)
- [ ] **Vector store / embeddings** (pgvector, Pinecone, Qdrant, Weaviate, Chroma) — apagar por `metadata.user_id`/`tenant_id`
- [ ] **Histórico de chats/prompts** e memórias de agente
- [ ] **Caches** (Redis, cache semântico de respostas de LLM, CDN)
- [ ] Logs de aplicação com identificadores (ou retenção curta documentada)
- [ ] Analytics e CDPs (GA4, Mixpanel, Amplitude, Segment, PostHog — usar APIs de user deletion)
- [ ] Operadores: CRM, e-mail marketing, suporte (Zendesk/Intercom), pagamentos (manter só o exigido por lei)
- [ ] Provedores de LLM: confirmar retenção (zero data retention ou janela curta) e pedir exclusão quando houver retenção
- [ ] Datasets de fine-tuning: remover e registrar; se o modelo já foi treinado, documentar a limitação técnica e a medida adotada (retreino na próxima versão, filtros de saída)
- [ ] Backups: com expiração documentada, não precisam ser editados um a um; garantir que um restore não "ressuscite" o titular (lista de supressão reaplicada após restore)
- [ ] **Exceções do art. 16** documentadas: notas fiscais, registros de acesso do Marco Civil (6 meses), obrigações trabalhistas/tributárias, defesa em processo. Manter só o mínimo, **bloqueado** para outros usos.

Padrões técnicos:
- **Crypto-shredding:** chave de criptografia por titular; destruir a chave torna os dados ilegíveis em todos os lugares (inclusive backups).
- **Soft delete não é exclusão.** `deleted_at` sem expurgo não atende ao art. 18, VI. Use soft delete apenas como etapa com expurgo agendado (ex.: 30 dias) e informe esse prazo ao titular.
- **Lista de supressão:** guardar só o hash do e-mail para não reenviar marketing — documentar a base legal (respeitar o opt-out).

## Decisões automatizadas (art. 20)

Aplica-se a decisões tomadas **unicamente** com base em tratamento automatizado que afetem interesses do titular — inclusive as que definem perfil pessoal, profissional, de consumo, de crédito ou aspectos da personalidade.

Exemplos em sistemas com IA: aprovação/negação de crédito, triagem de currículos, preço personalizado, bloqueio de conta por modelo antifraude, moderação automática que suspende usuário, score de risco, priorização de atendimento.

Implementação:
1. **Identificar** cada decisão automatizada com efeito relevante (registrar no ROPA e no RIPD).
2. **Informar** na política e no momento da decisão que ela foi automatizada.
3. **Canal de revisão:** botão/rota "pedir revisão" que abre pedido (`dsr_requests.type = 'review_automated'`). A lei não exige que a revisão seja feita por pessoa (o §3º que previa isso foi vetado), mas **revisão humana é a boa prática** e consta do PL 2338/2023.
4. **Explicação (§1º):** guardar, por decisão, critérios e fatores principais (regras disparadas, principais variáveis, versão do modelo, prompt/política usada). Segredo comercial pode limitar o detalhe, mas a ANPD pode auditar aspectos discriminatórios (§2º).
5. **Log de decisão** imutável: `decision_id, subject_id, model_version, inputs_hash, output, top_factors, timestamp, human_reviewed`.
6. **Teste de viés** periódico (princípio da não discriminação, art. 6º, IX).
