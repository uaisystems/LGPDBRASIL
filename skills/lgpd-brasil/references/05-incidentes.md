# 05 — Incidentes de segurança (art. 48 e Res. CD/ANPD nº 15/2024)

> **Se há incidente em curso agora:** pule para "Primeiras 24 horas". Conter primeiro, documentar sempre, comunicar no prazo.

## O que diz a lei

**Art. 48:** o controlador deve comunicar à ANPD **e ao titular** a ocorrência de incidente de segurança que possa acarretar **risco ou dano relevante** aos titulares.
- §1º — a comunicação deve conter, no mínimo: descrição da natureza dos dados afetados; informações sobre os titulares envolvidos; medidas técnicas e de segurança utilizadas, observados os segredos comercial e industrial; riscos relacionados ao incidente; motivos da demora, se a comunicação não foi imediata; medidas adotadas ou que serão adotadas para reverter ou mitigar os efeitos.
- §2º — a ANPD pode determinar ampla divulgação na mídia e medidas para reverter/mitigar.
- §3º — no juízo de gravidade, avalia-se a comprovação de medidas técnicas que tornem os dados ininteligíveis para terceiros não autorizados (ex.: criptografia forte com chave não comprometida).

O **operador** deve avisar o controlador — o contrato deve fixar prazo curto (ex.: 24–48h).

## Regulamento de Comunicação de Incidente (Res. CD/ANPD nº 15/2024)

- **Prazo:** comunicar à ANPD e aos titulares em **3 dias úteis** contados do **conhecimento** de que o incidente afetou dados pessoais (agentes de pequeno porte: prazo em dobro).
- Informações não disponíveis no prazo podem ser **complementadas** depois (prazo de 20 dias úteis da comunicação) — não espere ter tudo para comunicar.
- **Comunicação ao titular:** linguagem simples, direta e individual quando possível (e-mail, SMS, notificação no app); quando não for possível individualizar, por meios de ampla divulgação (site, redes sociais).
- **Registro de incidentes:** manter registro de **todos** os incidentes (inclusive os não comunicados) por no mínimo **5 anos**: data do conhecimento, descrição, dados afetados, avaliação de risco, medidas e justificativa para não comunicar, quando for o caso.
- Comunicação pelo canal eletrônico indicado no site da ANPD (gov.br/anpd).
- Confira o texto oficial vigente: `[verificar]` alterações posteriores a 2024 (inclusive após a transformação em agência pela Lei 15.352/2026).

### Quando há "risco ou dano relevante"

Relevante quando **puder afetar significativamente** interesses e direitos fundamentais dos titulares **e** envolver ao menos um destes fatores:
- dados pessoais **sensíveis**;
- dados de **crianças, adolescentes ou idosos**;
- dados **financeiros**;
- dados de **autenticação** em sistemas (senhas, tokens);
- dados protegidos por **sigilo** legal, judicial ou profissional;
- dados em **larga escala**.

"Afetar significativamente" inclui risco de dano material ou moral, discriminação, fraude financeira, roubo de identidade, violação à integridade física, entre outros.

Na dúvida, **comunique** e documente o raciocínio.

## Primeiras 24 horas — roteiro

1. **Conter:** revogar chaves e tokens expostos, fechar bucket público, derrubar endpoint vulnerável, bloquear conta comprometida, isolar máquina. Não apague evidências.
2. **Preservar evidências:** snapshots, logs de acesso, logs do provedor de nuvem, linha do tempo. Registrar a hora do **conhecimento** (inicia o prazo).
3. **Acionar** encarregado, responsável técnico, jurídico e direção. Um coordenador único.
4. **Medir escopo:** quais dados, quantos titulares, quais categorias (sensível? criança? financeiro? credenciais?), período de exposição, houve acesso efetivo ou só exposição?
5. **Avaliar risco** com os critérios acima → decidir comunicação (registrar decisão e justificativa).
6. **Mitigar para os titulares:** forçar troca de senha, invalidar sessões, alertar sobre phishing, orientar monitoramento de crédito se houver dado financeiro/documento.
7. **Comunicar ANPD e titulares** em até 3 dias úteis (modelo em `templates/plano-resposta-incidente.md`).
8. **Causa raiz e correção definitiva**; pós-mortem sem culpados; atualizar RIPD e plano.

## Incidentes típicos em sistemas com IA e código gerado por IA

| Incidente | Exemplo | Contenção |
|---|---|---|
| Chave exposta | chave de LLM ou `service_role` do Supabase no bundle JS ou em commit público | revogar/rotacionar já; auditar uso da chave nos logs do provedor |
| BaaS sem regras | Supabase sem RLS, Firebase com regras abertas → qualquer um lê a tabela `users` | ativar RLS/regras; verificar logs de acesso; medir extração |
| IDOR | `/api/invoices/123` retorna fatura de outro cliente trocando o ID | checagem de dono em todas as rotas; varrer logs por enumeração |
| Vazamento entre tenants no RAG | busca vetorial sem filtro de `tenant_id` responde com documentos de outra empresa | filtro obrigatório no retriever; reindexar com metadados |
| Prompt injection com exfiltração | documento malicioso instrui o agente a enviar dados para URL externa | bloquear egress das ferramentas, allowlist de domínios, confirmação humana em ações sensíveis |
| Histórico de chat exposto | conversas visíveis a outros usuários por bug de cache/sessão | desativar recurso; purgar cache; comunicar |
| PII em logs de terceiro | prompts completos com dados de saúde enviados à ferramenta de observabilidade | purgar no fornecedor; configurar scrubbing |
| Bucket público | uploads de documentos (RG, comprovantes) acessíveis por URL | tornar privado; URLs assinadas; verificar acessos |

## Comunicação ao titular — estrutura mínima

1. O que aconteceu (sem jargão) e quando.
2. Quais dados seus foram afetados.
3. Quais riscos você corre.
4. O que já fizemos.
5. O que você deve fazer agora (passos concretos).
6. Como falar com o encarregado (nome e canal).
