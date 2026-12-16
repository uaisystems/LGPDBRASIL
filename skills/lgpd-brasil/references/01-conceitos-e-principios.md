# 01 — Conceitos, escopo e princípios

## Quando a LGPD se aplica (art. 3º)

Aplica-se a qualquer tratamento de dados pessoais por pessoa natural ou jurídica, de direito público ou privado, **independentemente do país da sede ou de onde os dados estão**, desde que:

- a operação de tratamento seja feita no Brasil; **ou**
- o tratamento tenha por objetivo oferecer bens/serviços ou tratar dados de indivíduos localizados no Brasil; **ou**
- os dados tenham sido coletados no Brasil (titular estava no Brasil no momento da coleta).

Consequência prática: SaaS estrangeiro com clientes no Brasil está sujeito à LGPD. Servidor fora do país não afasta a lei — só adiciona a regra de transferência internacional (arts. 33–36).

## Quando NÃO se aplica (art. 4º)

- Pessoa natural para fins exclusivamente particulares e não econômicos.
- Fins exclusivamente jornalísticos, artísticos ou acadêmicos (para o acadêmico, aplicam-se arts. 7º e 11).
- Segurança pública, defesa nacional, segurança do Estado, investigação e repressão de infrações penais (lei específica).
- Dados vindos de fora do Brasil que não sejam objeto de comunicação/compartilhamento com agentes brasileiros, nem de transferência internacional com outro país que não o de origem, desde que o país de origem tenha proteção adequada.

## Definições que importam para software (art. 5º)

| Termo | Definição resumida | Exemplos em sistemas |
|---|---|---|
| Dado pessoal | Informação relacionada a pessoa natural identificada **ou identificável** | nome, e-mail, CPF, IP, device ID, cookie ID, geolocalização, voz, foto, ID de usuário, embedding derivado de texto pessoal |
| Dado pessoal sensível | Origem racial/étnica, convicção religiosa, opinião política, filiação sindical ou a organização religiosa/filosófica/política, saúde, vida sexual, genético, **biométrico** — quando vinculado a pessoa natural | laudo, CID, prescrição, foto usada para reconhecimento facial, digital, voz para autenticação, orientação sexual inferida |
| Dado anonimizado | Não permite identificação, com meios técnicos razoáveis disponíveis na ocasião | estatística agregada sem possibilidade de reidentificação |
| Anonimização | Meios técnicos razoáveis para perda da possibilidade de associação | k-anonimato, agregação, generalização |
| Pseudonimização (art. 13, §4º) | Dado perde associação, salvo com informação adicional mantida separada | hash com salt guardado à parte, tokenização — **continua sendo dado pessoal** |
| Titular | Pessoa natural a quem os dados se referem | usuário final, cliente do cliente, funcionário |
| Controlador | Quem toma as decisões sobre o tratamento | a empresa dona do produto; no B2B, geralmente o cliente |
| Operador | Quem trata em nome do controlador | SaaS B2B, provedor de nuvem, provedor de LLM via API, gateway de e-mail |
| Encarregado | Canal de comunicação entre controlador/operador, titulares e ANPD | DPO (pode ser pessoa física, jurídica ou comitê) |
| Agentes de tratamento | Controlador e operador | — |
| Tratamento | **Toda** operação: coleta, produção, recepção, classificação, utilização, acesso, reprodução, transmissão, distribuição, processamento, arquivamento, armazenamento, eliminação, avaliação, controle, modificação, comunicação, transferência, difusão, extração | enviar texto ao LLM é tratamento; gerar embedding é tratamento; ler log é tratamento |
| Consentimento | Manifestação livre, informada e inequívoca para finalidade determinada | checkbox não pré-marcado, específico por finalidade |
| Bloqueio | Suspensão temporária de qualquer operação, guardado o dado | flag `blocked` que impede uso mas preserva o registro |
| Eliminação | Exclusão de dado ou conjunto de dados | delete físico, crypto-shredding |
| Uso compartilhado | Comunicação, difusão, transferência internacional, interconexão | integração com CRM, envio para parceiro |
| RIPD | Documentação do controlador com descrição dos processos que podem gerar riscos e medidas de mitigação | DPIA |
| Autoridade nacional (ANPD) | **Agência Nacional de Proteção de Dados** — redação da Lei 15.352/2026 (inciso XIX: "entidade da administração pública responsável por zelar, implementar e fiscalizar") | — |

### Controlador × operador em SaaS e IA — como decidir

- **SaaS B2C** (você vende direto ao titular): você é **controlador**.
- **SaaS B2B** (empresa cliente insere dados de clientes dela): o cliente é controlador; você é **operador** desses dados. Mas você é **controlador** dos dados de cadastro/billing dos usuários do cliente e de qualquer uso próprio (ex.: treinar seu modelo com dados dos clientes → aí você passa a decidir finalidade = controlador, e precisa de base legal própria).
- **Provedor de LLM via API** (OpenAI, Anthropic, Google etc.) é, em regra, **operador** do seu sistema, desde que o contrato vede uso para treino próprio. Se o provedor usa os dados para treinar, ele age como controlador nessa finalidade — exige transparência e base legal.
- **Controladoria conjunta**: quando duas empresas definem juntas a finalidade (ex.: co-marketing com base compartilhada). Ambas respondem.

## Os 10 princípios (art. 6º) e como verificá-los em código

| Princípio | Pergunta de auditoria | Evidência típica |
|---|---|---|
| I — Finalidade | Cada dado tem propósito legítimo, específico, explícito e informado? | ROPA; política de privacidade; comentários no schema |
| II — Adequação | O uso real bate com a finalidade informada? | comparar política × código (ex.: política diz "não usamos para marketing" e há envio ao CRM) |
| III — Necessidade | É o mínimo necessário? | campos obrigatórios no form; colunas nunca lidas; data de nascimento completa quando só precisa de "maior de 18" |
| IV — Livre acesso | O titular consulta fácil e gratuitamente forma, duração e integralidade? | tela "Meus dados"; endpoint de exportação |
| V — Qualidade dos dados | Exatidão, clareza, relevância e atualização? | edição de perfil; correção; LLM alucinando sobre pessoas |
| VI — Transparência | Informações claras sobre tratamento e agentes? | política; avisos no ponto de coleta; aviso de que é IA |
| VII — Segurança | Medidas técnicas e administrativas contra acesso não autorizado e incidentes? | criptografia, RBAC, MFA, logs de acesso |
| VIII — Prevenção | Medidas para prevenir danos? | privacy by design, threat modeling, testes |
| IX — Não discriminação | Sem tratamento para fins discriminatórios ilícitos ou abusivos? | viés de modelos; scoring; filtros por CEP/gênero |
| X — Responsabilização e prestação de contas | Consegue demonstrar a eficácia das medidas? | logs de consentimento, registros, relatórios, testes |

Princípio da **boa-fé** (caput do art. 6º) rege todos.

## Privacy by design e by default (art. 46, §2º)

As medidas de segurança devem ser observadas **desde a fase de concepção do produto ou serviço até a sua execução**. Para software, isso significa:

- Configuração padrão mais protetiva (perfis privados, opt-in para marketing, analytics desligado até consentir).
- Requisito de privacidade no backlog e no Definition of Done.
- Revisão LGPD em PRs que tocam dado pessoal (Fluxo C da skill).
- RIPD antes de lançar feature de alto risco (IA com dado sensível, biometria, monitoramento, menores).

## Ciclo de vida do dado (usar no mapeamento)

1. **Coleta** — formulário, API, importação, scraping, sensor, inferência por IA.
2. **Processamento** — uso, classificação, enriquecimento, envio a LLM, geração de embedding.
3. **Retenção** — banco, backup, cache, logs, data warehouse, vector store, conversas salvas.
4. **Compartilhamento** — operadores, parceiros, integrações, exterior.
5. **Eliminação** — fim da finalidade, pedido do titular, revogação de consentimento, determinação da ANPD (art. 15). Conservação permitida só nos casos do art. 16 (obrigação legal/regulatória, pesquisa com anonimização quando possível, transferência a terceiro respeitada a lei, uso exclusivo do controlador com dado anonimizado e vedado acesso de terceiro).

**Atenção em sistemas com IA:** o dado "eliminado" do banco principal costuma sobreviver em backups, logs de prompt, caches de resposta, índices vetoriais, datasets de fine-tuning e memórias de agente. Todos entram no mapa.
