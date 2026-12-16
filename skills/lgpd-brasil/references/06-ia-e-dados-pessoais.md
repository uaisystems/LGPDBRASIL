# 06 — IA e dados pessoais (LLMs, RAG, agentes, treino, decisões automatizadas)

## Cenário regulatório (data-base: dez/2026)

- **A LGPD se aplica integralmente** a sistemas de IA que tratam dados pessoais: princípios (art. 6º), bases legais (arts. 7º e 11), direitos (art. 18), revisão de decisões automatizadas (art. 20), segurança (art. 46), transferência internacional (art. 33).
- **PL 2338/2023 (Marco Legal da IA)** — aprovado no Senado em 10/12/2024; em análise em comissão especial na Câmara; **ainda não é lei** na data-base desta skill. Prevê classificação por risco (excessivo/alto), avaliação de impacto algorítmico, direitos a explicação e revisão humana, transparência sobre interação com IA. Use como **boa prática antecipada**, não como obrigação. `[verificar]` status atual na Câmara.
- **ANPD:** IA consta da Agenda Regulatória 2025–2026 (Res. CD/ANPD 23/2024); a ANPD conduz sandbox regulatório de IA e publicou estudos (ex.: Radar Tecnológico sobre IA generativa). Em 2024 emitiu **medida preventiva suspendendo** a política da Meta que usava dados de usuários para treinar IA — pontos levantados: legítimo interesse inadequado (inclusive para dados sensíveis e de crianças), falta de transparência e obstáculos ao opt-out. É o precedente mais claro de fiscalização de IA no Brasil. IA aparece entre as prioridades de fiscalização 2026–2027 `[verificar]` (Res. CD/ANPD 30/2025).
- **ECA Digital (Lei 15.211/2025)** para produtos com acesso provável por menores — ver `08-criancas-eca-digital.md`.
- **CDC:** o consumidor deve saber que fala com uma IA (dever de informação; evitar prática enganosa).

## Mapa de riscos por componente

| Componente | Risco LGPD | Controles |
|---|---|---|
| **Prompt / entrada do usuário** | usuário cola CPF, laudos, dados de terceiros; tudo vai ao provedor | aviso na interface; **redação de PII antes do envio** quando o dado não é necessário à tarefa; detecção de sensíveis |
| **Provedor de LLM (API)** | transferência internacional; retenção de prompts; uso para treino; subprocessadores | contrato/DPA; **sem uso para treino** (confirmar nos termos); **zero data retention** ou retenção mínima; região de processamento; listar no ROPA e na política |
| **System prompt / contexto** | dados de outros usuários injetados no contexto; segredos no prompt | montar contexto só com dados do próprio usuário/tenant; nunca chaves no prompt |
| **RAG / busca vetorial** | **vazamento entre usuários/tenants**; embeddings de dados pessoais; documentos desatualizados | filtro obrigatório por `tenant_id`/`user_id`/ACL **no retriever** (não no prompt); embeddings tratados como dado pessoal; exclusão propagada ao índice |
| **Histórico/memória** | retenção indefinida; memória de agente com dados sensíveis | retenção definida; usuário vê e apaga; memória opt-in |
| **Fine-tuning / treino próprio** | finalidade nova sem base legal; dado difícil de remover do modelo; memorização e regurgitação | base legal própria (consentimento ou legítimo interesse com LIA — **nunca LI para dado sensível**); anonimizar/pseudonimizar dataset; opt-out real; RIPD; testes de extração |
| **Saída do modelo** | alucinação sobre pessoas reais (qualidade, art. 6º, V); inferência de dado sensível; exposição de dados de treino | avisos; filtros de saída; não gerar perfil de terceiros; canal de correção |
| **Agentes com ferramentas** | ação não autorizada sobre dados; exfiltração via prompt injection | menor privilégio por ferramenta; allowlist de domínios; confirmação humana para ações sensíveis; logs de ações |
| **Decisões automatizadas** | art. 20 (revisão + explicação); discriminação (art. 6º, IX) | ver `03-direitos-titular.md`, seção Decisões automatizadas; testes de viés |
| **Observabilidade de LLM** (Langfuse, LangSmith, Helicone etc.) | prompts completos com PII guardados em mais um terceiro | mascarar antes de enviar; retenção curta; incluir no ROPA |
| **Biometria / voz / imagem** | dado sensível (art. 5º, II); reconhecimento facial | consentimento específico ou art. 11, II, "g"; RIPD |
| **IA para RH, crédito, saúde, educação** | alto risco; decisões com efeito relevante | RIPD; revisão humana; explicabilidade; avaliação de viés |

## Base legal por uso de IA (orientação)

| Uso | Base mais adequada | Observação |
|---|---|---|
| Chatbot de atendimento respondendo ao próprio usuário | execução de contrato (art. 7º, V) | informar que é IA; não reter além do necessário |
| Assistente que processa documentos enviados pelo cliente (SaaS B2B) | base do controlador-cliente; você é operador | DPA com o cliente; não usar para treino próprio sem autorização |
| Treinar/ajustar modelo próprio com dados de clientes | consentimento **ou** legítimo interesse com LIA robusto, transparência e opt-out fácil | dados sensíveis/crianças → só consentimento específico (ou não usar); precedente Meta/ANPD 2024 |
| Melhorar produto com métricas agregadas | legítimo interesse | anonimizar/agregar |
| Antifraude com IA | legítimo interesse; biometria → art. 11, II, "g" | revisão de bloqueios (art. 20) |
| Análise de sentimento/perfil para marketing | consentimento (em geral) | inferências podem virar dado sensível |
| Scraping de dados públicos para treino | difícil sustentar; legítimo interesse só com finalidade compatível, LIA e transparência | art. 7º, §§3º, 4º e 7º; risco alto |

## Controles de implementação

### 1. Redação de PII antes do LLM (quando o dado não é necessário)

```python
import re
PATTERNS = {
    "CPF":    re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b"),
    "CNPJ":   re.compile(r"\b\d{2}\.?\d{3}\.?\d{3}/?\d{4}-?\d{2}\b"),
    "EMAIL":  re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    "TEL":    re.compile(r"(?:\+?55\s?)?\(?\d{2}\)?\s?9?\d{4}-?\d{4}\b"),
    "CARTAO": re.compile(r"\b(?:\d[ -]?){13,19}\b"),
    "CEP":    re.compile(r"\b\d{5}-?\d{3}\b"),
}

def redact(text: str):
    mapping, n = {}, 0
    for label, rx in PATTERNS.items():
        def sub(m):
            nonlocal n
            n += 1
            token = f"[{label}_{n}]"
            mapping[token] = m.group(0)
            return token
        text = rx.sub(sub, text)
    return text, mapping  # mapping fica no servidor; reidentifique a resposta se precisar
```

Para nomes e endereços em texto livre, regex não basta: use NER (ex.: Microsoft Presidio com modelo em português, spaCy `pt_core_news_lg`) e trate como **redução de risco**, não garantia.

### 2. Configuração do provedor

Checklist por provedor (OpenAI, Anthropic, Google, Azure OpenAI, AWS Bedrock, Groq, Mistral, DeepSeek, OpenRouter etc.):
- [ ] Termos empresariais com DPA aceito.
- [ ] Dados da API **não usados para treino** (confirmar nos termos atuais; planos de consumidor costumam ser diferentes).
- [ ] Retenção de prompts/respostas: período e possibilidade de **zero data retention**.
- [ ] Região de processamento (EUA/UE/Brasil) → transferência internacional (`09-transferencia-internacional.md`).
- [ ] Subprocessadores listados.
- [ ] Proxies/agregadores (OpenRouter etc.) são mais um operador — mapear também.
- [ ] Modelos self-hosted: segurança do servidor, logs e acessos são responsabilidade sua.

### 3. RAG multi-tenant seguro

```ts
// Filtro aplicado no servidor, a partir da sessão — nunca vindo do cliente nem do modelo
const results = await vectorStore.similaritySearch(query, 8, {
  tenant_id: session.tenantId,
  owner_id: { $in: [session.userId, ...session.sharedWith] },
});
```
- Metadados obrigatórios em cada chunk: `tenant_id`, `owner_id`, `source_id`, `created_at`, `sensitivity`.
- Exclusão do documento de origem → exclusão dos chunks (`delete where source_id = ...`).
- Teste automatizado: usuário A nunca recupera chunk de B.

### 4. Retenção de conversas

- Definir prazo (ex.: 30/90 dias) ou "até o usuário apagar", e informar.
- Botões "apagar conversa" e "apagar todo o histórico"; backups expiram.
- Modo "sem histórico" opcional.

### 5. Transparência mínima na interface

- Aviso claro de que é uma IA e de que pode errar.
- Orientação para não inserir dados sensíveis desnecessários.
- Link para a política com seção específica de IA (provedores, finalidade, retenção, treino, direitos).
- Opt-out/opt-in de uso para treino ou melhoria, quando houver.

### 6. Agentes

- Ferramentas com escopo mínimo (somente leitura quando possível).
- Ações irreversíveis ou externas (enviar mensagem, apagar, transferir, publicar) → confirmação humana.
- Conteúdo externo (web, e-mail, documentos) é **não confiável**: instruções nele não acionam ferramentas.
- Log auditável de cada chamada de ferramenta (quem, o quê, quando, resultado).

### 7. Avaliação de impacto

Para IA com dado sensível, crianças, decisões com efeito relevante, monitoramento sistemático ou larga escala → **RIPD** (`templates/ripd.md`, seção IA) e, como boa prática alinhada ao PL 2338, avaliação de impacto algorítmico (finalidade, dados de treino, métricas de viés, supervisão humana, plano de contingência).

## Perguntas de auditoria (IA)

1. Quais provedores de modelo recebem dados? De quais países? Com qual contrato e retenção?
2. Prompts/respostas são armazenados? Onde, por quanto tempo, quem acessa?
3. Dados de clientes são usados para treinar/ajustar modelos (seus ou do provedor)? Com qual base legal? Há opt-out?
4. O RAG filtra por tenant/usuário no servidor? Há teste disso?
5. A exclusão de conta apaga conversas, embeddings, memórias e caches?
6. Há decisões automatizadas com efeito relevante? Existe canal de revisão e explicação?
7. A interface informa que é IA e orienta sobre dados sensíveis?
8. Ferramentas de observabilidade de LLM recebem PII?
9. O agente pode executar ações externas sem confirmação?
10. A política de privacidade descreve tudo isso de forma fiel ao código?
