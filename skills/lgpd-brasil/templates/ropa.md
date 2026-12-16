# Registro das Operações de Tratamento (ROPA) — [SISTEMA]

Base: art. 37 da LGPD. Atualizado em: [AAAA-MM-DD] · Responsável: [NOME]

<!--
INSTRUÇÕES PARA O AGENTE
- Gere uma linha por operação/finalidade (não por tabela). Ex.: "Cadastro", "Login", "Cobrança", "Chat com IA", "Marketing", "Analytics", "Suporte", "Logs de segurança".
- Fonte: schemas, migrations, models, formulários, integrações, variáveis de ambiente de terceiros, chamadas HTTP externas.
- Sensível = art. 5º, II (inclui inferências). Menores = sinalizar.
- Risco alto (Res. 2/2022): 1 critério geral (larga escala | afeta significativamente direitos) + 1 específico (tecnologia emergente/IA | vigilância | decisão automatizada | sensíveis/crianças/idosos) → RIPD = Sim.
-->

## Agentes

| Papel | Nome | Contato |
|---|---|---|
| Controlador | | |
| Encarregado | | |
| Operadores principais | ver tabela de terceiros | |

## Operações

| # | Operação | Titulares | Dados (campos) | Sensível? | Menores? | Finalidade | Base legal | Fonte | Armazenamento (sistema/região) | Compartilhamento (quem/país) | Retenção e eliminação | Segurança | Decisão automatizada? | Risco | RIPD? | LIA? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Cadastro de usuário | usuários | nome, e-mail, hash de senha | Não | Não | criar e manter conta | art. 7º, V | titular | Postgres ([região]) | hospedagem ([país]) | vida da conta + 30 dias | TLS, criptografia em repouso, Argon2id | Não | Baixo | Não | — |
| 2 | Chat com IA | usuários | mensagens, arquivos enviados | Possível | — | responder solicitações | art. 7º, V | titular | tabela `messages`, vetor `[x]` | provedor LLM ([país]) | [30] dias | redação de PII, ZDR | Não | [Médio/Alto] | [Sim] | — |
| 3 | Logs de segurança | usuários | IP, user agent, data/hora | Não | — | segurança; Marco Civil | art. 7º, II e IX | sistema | [ferramenta] | [ ] | 6 meses | acesso restrito | Não | Baixo | Não | [Sim] |
| | | | | | | | | | | | | | | | | |

## Terceiros / operadores

| Fornecedor | Serviço | Dados recebidos | País | Contrato/DPA | Mecanismo transferência (art. 33) | Retenção no fornecedor | Usa para treino? |
|---|---|---|---|---|---|---|---|
| | hospedagem | | | | CPC ANPD | | — |
| | LLM | | | | CPC ANPD | | Não |
| | e-mail | | | | | | — |
| | analytics | | | | | | — |

## Tabela de temporalidade

| Categoria | Prazo | Gatilho | Ação ao fim | Fundamento |
|---|---|---|---|---|
| Conta | enquanto ativa | exclusão pelo usuário | exclusão em 30 dias | art. 16 |
| Registros de acesso | 6 meses | criação | exclusão | Marco Civil art. 15 |
| Notas fiscais | [5 anos] | emissão | exclusão | legislação tributária |
| Conversas de IA | [30 dias] | criação | exclusão | política |
| Leads | [12 meses] | último contato | exclusão | LIA |
