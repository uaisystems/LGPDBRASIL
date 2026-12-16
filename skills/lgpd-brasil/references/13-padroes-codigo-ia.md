# 13 — Falhas típicas em código gerado por IA + padrões de busca por stack

Código gerado por agentes (Lovable, Bolt, v0, Cursor, Claude Code, Codex, Replit etc.) funciona rápido, mas repete os mesmos erros de privacidade. Verifique **todos** abaixo em projetos "vibe-coded".

## Top 15 falhas recorrentes

| # | Falha | Como encontrar | Correção | Checklist |
|---|---|---|---|---|
| 1 | Supabase sem RLS ou com policy `using (true)` | migrations sem `ENABLE ROW LEVEL SECURITY`; `using (true)`; painel → tabelas "unrestricted" | ativar RLS em todas as tabelas; policies por `auth.uid()` | SEG-03 |
| 2 | `service_role`/chave secreta no frontend | `SUPABASE_SERVICE_ROLE`, `service_role`, `sk_live_`, `sk-` em arquivos de cliente ou `NEXT_PUBLIC_*`/`VITE_*` com segredo | mover para backend/edge function; rotacionar | SEG-05 |
| 3 | Firebase com regras abertas | `allow read, write: if true;` ou `if request.time < timestamp.date(...)` | regras por `request.auth.uid` | SEG-03 |
| 4 | Rota de API sem autenticação ou sem checar dono | handlers que buscam por `id` do parâmetro sem filtro por usuário | middleware de auth + `where owner_id = session.user` | SEG-01/02 |
| 5 | `console.log`/`print` de objetos de usuário, tokens e respostas de LLM | `console.log(user`, `print(request.json`, `logger.info(body` | remover; logger com redação | SEG-04 |
| 6 | Chave de LLM no cliente; chamada direta do navegador ao provedor | `dangerouslyAllowBrowser: true`; `fetch("https://api.openai.com` em componente | proxy no backend com auth e rate limit | SEG-05, IA-01 |
| 7 | Formulários pedindo dados demais | campos CPF, RG, data de nascimento, endereço completo sem uso | remover ou tornar opcional com finalidade | MAP-04 |
| 8 | Seeds/fixtures com dados reais ou realistas copiados de produção | CPFs válidos, e-mails reais em `seed.*`, `fixtures/`, `*.json` de teste | dados sintéticos (Faker com locale pt_BR) | SEG-10 |
| 9 | Senha com MD5/SHA-1/SHA-256 ou guardada em texto | `md5(`, `sha1(`, `createHash('sha256')` próximo de `password` | Argon2id/bcrypt | SEG-06 |
| 10 | "Excluir conta" que só faz `is_active=false` | handler de delete que só atualiza flag | fluxo de exclusão real (`03-direitos-titular.md`) | DIR-04, RET-03 |
| 11 | Analytics/pixels no `<head>` sem banner | `gtag`, `fbq`, `hotjar`, `clarity` no layout raiz | gestor de consentimento com bloqueio prévio | CON-05 |
| 12 | Política de privacidade genérica gerada por IA | texto que não cita os provedores reais, menciona GDPR mas não LGPD, sem encarregado | reescrever a partir do ROPA (`templates/politica-privacidade.md`) | TRA-02/03 |
| 13 | Uploads em bucket público | `public: true`, `getPublicUrl`, ACL `public-read` para documentos | bucket privado + URL assinada | SEG-08 |
| 14 | RAG sem filtro por usuário/tenant | `similaritySearch(query)` sem filtro; `match_documents` sem `tenant_id` | filtro no servidor | IA-03 |
| 15 | Mensagens de erro expondo dados/stack | `res.status(500).json(err)`; `debug=True` em produção | erro genérico + log interno redigido | SEG-04 |

## Padrões de busca (grep/ripgrep)

Use `rg -n -i "<padrão>" --glob '!node_modules' --glob '!dist' --glob '!.git'`.

### Dados pessoais e sensíveis (nomes de campos)

```
\b(cpf|cnpj|rg|cnh|passaporte|pis|nis|titulo_eleitor|ctps)\b
\b(email|e_mail|telefone|celular|phone|whatsapp|endereco|address|cep|zipcode)\b
\b(data_nascimento|birth_?date|dob|idade|age|genero|gender|sexo)\b
\b(nome_mae|mother_name|estado_civil|renda|salario|income)\b
\b(geoloc|latitude|longitude|lat|lng|location)\b
\b(ip_address|user_agent|device_id|fingerprint|advertising_id)\b
# Sensíveis (art. 5º, II)
\b(saude|health|diagnostico|diagnosis|cid|doenca|medicamento|prescri|exame|laudo|prontuario|alergia)\b
\b(biometri|face_?id|facial|digital|fingerprint|voiceprint|retina|selfie)\b
\b(raca|race|etnia|ethnicity|cor_pele|religi|politic|partido|sindic|union_member)\b
\b(orientacao_sexual|sexual_orientation|vida_sexual|hiv|genetic|genetico|dna)\b
```

### Vazamento em logs

```
(console\.(log|info|debug|warn|error)|print\(|logger\.(info|debug|warn|error)|log\.(Print|Info))\(.*(cpf|email|senha|password|token|user|req\.body|request\.(json|body|data))
```

### Segredos

```
sk-[A-Za-z0-9_-]{20,}                   # OpenAI
sk-ant-[A-Za-z0-9_-]{20,}               # Anthropic
AIza[0-9A-Za-z_-]{35}                   # Google
AKIA[0-9A-Z]{16}                        # AWS
sk_live_[0-9a-zA-Z]{20,}                # Stripe
service_role                            # Supabase (contexto)
-----BEGIN (RSA |EC )?PRIVATE KEY-----
(password|senha|secret|token)\s*[:=]\s*["'][^"']{6,}["']
```

### Provedores de IA / chamadas de LLM

```
api\.openai\.com|from openai|require\(['"]openai|@anthropic-ai|from anthropic|generativelanguage\.googleapis|@google/genai|google\.generativeai|cohere|mistralai|groq|openrouter|bedrock-runtime|azure.*openai|ollama|langchain|llamaindex|@ai-sdk|vercel/ai
dangerouslyAllowBrowser
```

### Vetores / RAG

```
pinecone|qdrant|weaviate|chroma|pgvector|vector\(|similaritySearch|match_documents|embeddings?\.create|embed_documents
```

### Rastreadores

```
gtag\(|googletagmanager|google-analytics|fbq\(|connect\.facebook\.net|hotjar|clarity\.ms|tiktok.*pixel|analytics\.track|mixpanel|amplitude|posthog|segment\.com|linkedin.*insight|doubleclick|fullstory|logrocket
```

### Criptografia fraca

```
md5\(|sha1\(|createHash\(['"](md5|sha1)['"]\)|hashlib\.(md5|sha1)\(|MessageDigest\.getInstance\("(MD5|SHA-1)"\)
```

### Cookies inseguros

```
(httpOnly|httponly)\s*[:=]\s*false
(secure)\s*[:=]\s*false
document\.cookie\s*=
```

### BaaS

```
using\s*\(\s*true\s*\)
allow\s+read,\s*write\s*:\s*if\s+true
create table(?![\s\S]*enable row level security)   # revisar manualmente por tabela
```

### Sinais de direitos do titular (positivos)

```
delete.*account|excluir.*conta|deleteUser|delete_user|/me/export|export.*data|exportar.*dados|data.?portability|consent|consentimento|privacy|privacidade
```

## Notas por stack

- **Next.js/React:** variáveis `NEXT_PUBLIC_*` vão para o bundle; nada secreto nelas. Server Actions e Route Handlers precisam de checagem de sessão própria. `middleware.ts` não substitui autorização por recurso.
- **Vite/SPA:** `VITE_*` é público. SPA sem backend chamando Supabase depende 100% de RLS.
- **Supabase:** conferir também Storage policies e funções `security definer`.
- **Firebase:** conferir Firestore, Realtime Database e Storage rules.
- **Django:** `DEBUG=False`, `SECURE_*`, `SESSION_COOKIE_SECURE`, uso de `make_password`; querysets filtrados por `request.user`.
- **Laravel:** `$fillable`/`$hidden` em models com PII; policies/gates; `APP_DEBUG=false`.
- **Express/Nest:** `helmet`, `express-rate-limit`, guards por recurso.
- **Mobile (RN/Flutter):** chaves não ficam seguras no app; SDKs de analytics desativados até consentimento; armazenamento seguro (Keychain/Keystore).
- **Python/IA:** `langchain` callbacks e tracing (LangSmith) enviam prompts completos — configurar `hide_inputs`/redação.
