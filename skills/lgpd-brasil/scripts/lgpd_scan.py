#!/usr/bin/env python3
"""
lgpd_scan.py — triagem estática de riscos LGPD em repositórios de software.

Parte da skill `lgpd-brasil`. Somente biblioteca padrão (Python 3.8+).
NÃO substitui revisão humana: cada achado deve ser confirmado lendo o código.

Uso:
  python lgpd_scan.py <raiz> [--format md|json] [--out ARQUIVO] [--fail-on critico|alto]
                             [--include-tests] [--max-kb 512]

Saída: inventário de dados pessoais/sensíveis, achados por severidade (com
artigo da LGPD e ID do checklist), sinais positivos de conformidade e lacunas.
Dados pessoais e segredos aparecem MASCARADOS no relatório.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import date

VERSION = "1.0.0"

SKIP_DIRS = {
    "node_modules", ".git", ".hg", ".svn", "dist", "build", "out", ".next", ".nuxt",
    ".svelte-kit", ".output", "vendor", "venv", ".venv", "env", "__pycache__", "coverage",
    ".turbo", ".cache", "target", "bin", "obj", "Pods", ".gradle", ".idea", ".vscode",
    ".terraform", "bower_components", "jspm_packages", ".pytest_cache", ".mypy_cache",
    "site-packages", ".expo", ".vercel", ".netlify", "storybook-static",
}
SKIP_FILES = {
    "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "bun.lockb", "poetry.lock",
    "Pipfile.lock", "composer.lock", "Cargo.lock", "go.sum", "Gemfile.lock",
}
CODE_EXT = {
    ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte", ".astro",
    ".py", ".rb", ".php", ".java", ".kt", ".kts", ".go", ".rs", ".cs", ".swift", ".dart",
    ".sql", ".prisma", ".graphql", ".gql", ".html", ".htm", ".ejs", ".hbs", ".twig",
    ".blade.php", ".yml", ".yaml", ".toml", ".json", ".env", ".ini", ".cfg", ".conf",
    ".rules", ".tf", ".sh", ".ps1", ".xml", ".properties", ".erb", ".jinja", ".j2",
}
TEST_HINT = re.compile(r"(^|[\\/])(tests?|__tests__|spec|specs|e2e|cypress|playwright)([\\/]|$)|\.(test|spec)\.", re.I)
PLACEHOLDER = re.compile(r"(x{4,}|your[_-]?|<[^>]+>|example|changeme|dummy|placeholder|\*{4,}|\.\.\.|replace[_-]?me|test[_-]?key|fake)", re.I)

SEV_ORDER = ["CRÍTICO", "ALTO", "MÉDIO", "BAIXO", "INFO"]

# ---------------------------------------------------------------------------
# Inventário de dados pessoais (nomes de campos/identificadores)
# ---------------------------------------------------------------------------
PII_FIELDS = {
    "identificação": r"\b(cpf|cnpj|rg|cnh|passaporte|passport|pis|nis|titulo_?eleitor|ctps|ssn|national_?id|document_?number|numero_?documento)\b",
    "contato": r"\b(e_?mail|telefone|celular|phone(_?number)?|whatsapp|mobile)\b",
    "endereço/localização": r"\b(endereco|address|logradouro|cep|zip_?code|postal_?code|latitude|longitude|geoloc\w*|geo_?location)\b",
    "nascimento/idade/gênero": r"\b(data_?nascimento|birth_?date|birthday|date_?of_?birth|dob|genero|gender|sexo)\b",
    "financeiro": r"\b(card_?number|numero_?cartao|cartao_?credito|credit_?card|cvv|iban|agencia|conta_?bancaria|bank_?account|renda|salario|income|chave_?pix|pix_?key)\b",
    "identificadores online": r"\b(ip_?address|endereco_?ip|user_?agent|device_?id|advertising_?id|idfa|gaid|fingerprint_?id)\b",
    "família/pessoal": r"\b(nome_?mae|mother_?name|nome_?pai|estado_?civil|marital_?status)\b",
}
SENSITIVE_FIELDS = {
    "saúde": r"\b(saude|health|diagnostic\w*|diagnosis|cid10|cid_?\d*|doenca|disease|medicamento|medication|prescri\w+|exame|laudo|prontuario|medical_?record|alergia|allerg\w+|deficiencia|disability|gestante|pregnan\w+)\b",
    "biometria": r"\b(biometri\w*|face_?id|facial_?\w*|face_?embedding|impressao_?digital|fingerprint(?!_?id)|voiceprint|voice_?print|retina|iris_?scan|selfie)\b",
    "origem racial/étnica": r"\b(raca|race|etnia|ethnicity|cor_?pele|skin_?color)\b",
    "religião/filosofia/política": r"\b(religi\w+|crenca|belief|partido|political_?\w*|filiacao_?\w*|sindica\w*|union_?member\w*)\b",
    "vida sexual/orientação": r"\b(orientacao_?sexual|sexual_?orientation|vida_?sexual|sex_?life|hiv)\b",
    "genético": r"\b(genetic\w*|genetico|dna|genoma|genome)\b",
    "menores": r"\b(menor_?de_?idade|is_?minor|crianca|child(ren)?_?\w*|responsavel_?legal|parental_?consent|guardian)\b",
}

# ---------------------------------------------------------------------------
# Regras de achados
# ---------------------------------------------------------------------------
LOG_CALL = r"(console\.(log|info|debug|warn|error|trace)|\bprint\(|logger\.(info|debug|warn|warning|error|exception|critical)|logging\.(info|debug|warning|error)|\blog\.(Print\w*|Info\w*|Debug\w*|Warn\w*|Error\w*)|Log\.(d|i|w|e)\(|error_log\(|var_dump\(|print_r\(|puts\s)"
PII_IN_LOG = r"(cpf|cnpj|e_?mail|senha|password|passwd|token|secret|cart(a|ã)o|card|telefone|phone|user\b|usuario|req\.body|request\.(json|body|data|form)|prompt|messages)"

RULES = [
    # --- Segredos -----------------------------------------------------------
    dict(id="SECRET-OPENAI", sev="CRÍTICO", cat="Segredos", rx=r"sk-(?:proj-)?[A-Za-z0-9_\-]{20,}", ck="SEG-05", art="art. 46",
         msg="Possível chave de API OpenAI no código.", fix="Mover para variável de ambiente no servidor e ROTACIONAR a chave."),
    dict(id="SECRET-ANTHROPIC", sev="CRÍTICO", cat="Segredos", rx=r"sk-ant-[A-Za-z0-9_\-]{20,}", ck="SEG-05", art="art. 46",
         msg="Possível chave de API Anthropic no código.", fix="Mover para o servidor e rotacionar."),
    dict(id="SECRET-GOOGLE", sev="CRÍTICO", cat="Segredos", rx=r"AIza[0-9A-Za-z_\-]{35}", ck="SEG-05", art="art. 46",
         msg="Possível chave de API Google no código (avalie se é chave pública restrita, ex.: Firebase web).", fix="Restringir a chave por domínio/API ou mover para o servidor."),
    dict(id="SECRET-AWS", sev="CRÍTICO", cat="Segredos", rx=r"\bAKIA[0-9A-Z]{16}\b", ck="SEG-05", art="art. 46",
         msg="Possível Access Key AWS.", fix="Revogar e usar IAM roles/gerenciador de segredos."),
    dict(id="SECRET-STRIPE", sev="CRÍTICO", cat="Segredos", rx=r"\b(sk|rk)_live_[0-9a-zA-Z]{20,}", ck="SEG-05", art="art. 46",
         msg="Possível chave secreta Stripe (produção).", fix="Rotacionar e mover para o servidor."),
    dict(id="SECRET-PRIVKEY", sev="CRÍTICO", cat="Segredos", rx=r"-----BEGIN (RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----", ck="SEG-05", art="art. 46",
         msg="Chave privada no repositório.", fix="Remover, rotacionar e usar gerenciador de segredos."),
    dict(id="SECRET-SUPABASE-SR", sev="CRÍTICO", cat="Segredos", rx=r"(service_role|SERVICE_ROLE_KEY)", ck="SEG-05", art="art. 46",
         msg="Referência à chave service_role do Supabase — CRÍTICO se estiver em código de cliente/variável pública.", fix="Usar service_role só no servidor; nunca em NEXT_PUBLIC_/VITE_/app mobile.",
         only_client=True),
    dict(id="SECRET-PUBLIC-ENV", sev="CRÍTICO", cat="Segredos", rx=r"\b(NEXT_PUBLIC|VITE|REACT_APP|EXPO_PUBLIC|NUXT_PUBLIC|PUBLIC)_[A-Z0-9_]*(SECRET|PRIVATE|SERVICE_ROLE|OPENAI|ANTHROPIC|STRIPE_SECRET|API_KEY_SECRET)[A-Z0-9_]*", ck="SEG-05", art="art. 46",
         msg="Variável de ambiente pública com nome de segredo (vai para o bundle do navegador).", fix="Renomear sem prefixo público e usar apenas no servidor."),
    dict(id="SECRET-GENERIC", sev="ALTO", cat="Segredos", rx=r"(?i)\b(password|passwd|senha|secret|api_?key|access_?token|auth_?token|client_?secret)\b\s*[:=]\s*[\"'][^\"'\s]{8,}[\"']", ck="SEG-05", art="art. 46",
         msg="Credencial possivelmente fixa no código.", fix="Mover para variável de ambiente/gerenciador de segredos.", placeholder_check=True),

    # --- PII em logs ----------------------------------------------------------
    dict(id="LOG-PII", sev="ALTO", cat="Logs", rx=LOG_CALL + r".*" + PII_IN_LOG, ck="SEG-04", art="arts. 6º, III; 46",
         msg="Log possivelmente contendo dados pessoais, credenciais ou prompts.", fix="Remover do log ou mascarar; usar logger com redação de campos.", flags=re.I),

    # --- Criptografia fraca ---------------------------------------------------
    dict(id="CRYPTO-WEAK-PASS", sev="CRÍTICO", cat="Criptografia", rx=r"(?i)(md5|sha1|sha-1|sha256|createHash\(['\"](md5|sha1|sha256)['\"]\)|hashlib\.(md5|sha1|sha256)).*(pass|senha|pwd)|(pass|senha|pwd).*(md5|sha1|hashlib\.(md5|sha1|sha256)|createHash\(['\"](md5|sha1|sha256)['\"]\))",
         ck="SEG-06", art="art. 46", msg="Senha com hash rápido/fraco (MD5/SHA).", fix="Usar Argon2id, bcrypt (cost ≥ 12) ou scrypt."),
    dict(id="CRYPTO-WEAK", sev="BAIXO", cat="Criptografia", rx=r"(?i)\bmd5\(|\bsha1\(|createHash\(['\"](md5|sha1)['\"]\)|hashlib\.(md5|sha1)\(|MessageDigest\.getInstance\(\"(MD5|SHA-1)\"\)",
         ck="SEG-07", art="art. 46", msg="Uso de MD5/SHA-1 (verifique se protege dado pessoal).", fix="Para integridade/segurança, usar SHA-256+ ou HMAC; para senhas, Argon2id/bcrypt."),

    # --- IA / LLM -------------------------------------------------------------
    dict(id="AI-BROWSER-KEY", sev="CRÍTICO", cat="IA", rx=r"dangerouslyAllowBrowser\s*:\s*true", ck="IA-01", art="art. 46",
         msg="SDK de LLM configurado para rodar no navegador (expõe chave e dados).", fix="Chamar o modelo via backend autenticado com rate limit."),
    dict(id="AI-PROVIDER", sev="INFO", cat="IA", rx=r"(api\.openai\.com|from openai|require\(['\"]openai|['\"]openai['\"]|@anthropic-ai/sdk|from anthropic|import anthropic|generativelanguage\.googleapis|@google/genai|@google/generative-ai|google\.generativeai|google\.genai|vertexai|cohere|mistralai|@mistralai|groq-sdk|from groq|openrouter\.ai|bedrock-runtime|AzureOpenAI|azure/openai|ollama|@ai-sdk/|from ['\"]ai['\"]|langchain|llama_index|llamaindex|deepseek)",
         ck="IA-01", art="arts. 33; 39; 46", msg="Integração com provedor de IA/LLM detectada.", fix="Mapear no ROPA: dados enviados, contrato/DPA, retenção, uso para treino, país (transferência internacional).", flags=re.I, aggregate=True),
    dict(id="AI-OBSERVABILITY", sev="MÉDIO", cat="IA", rx=r"(?i)(langsmith|LANGCHAIN_TRACING|langfuse|helicone|braintrust|arize|phoenix\.otel|wandb\.init|weave\.init)",
         ck="IA-10", art="arts. 37; 46", msg="Ferramenta de observabilidade/tracing de LLM (prompts podem conter PII).", fix="Mascarar entradas/saídas, retenção curta, incluir no ROPA e DPA.", aggregate=True),
    dict(id="AI-VECTOR", sev="INFO", cat="IA", rx=r"(?i)(pinecone|qdrant|weaviate|chromadb|chroma\.|pgvector|vector\(\d+\)|similarity_?search|match_documents|embeddings?\.create|embed_documents|embedQuery|embedDocuments)",
         ck="IA-03", art="art. 46", msg="Busca vetorial/embeddings (RAG) detectada.", fix="Garantir filtro por tenant/usuário no servidor e exclusão propagada aos vetores (IA-03, IA-06).", aggregate=True),
    dict(id="AI-RAG-NOFILTER", sev="MÉDIO", cat="IA", rx=r"(?i)(similarity_?search(_with_score)?|similaritySearch(WithScore)?|\.query)\(\s*[A-Za-z_][\w.]*\s*(,\s*(k\s*=\s*)?\d+\s*)?\)",
         ck="IA-03", art="art. 46", msg="Busca vetorial aparentemente sem filtro de metadados (tenant/usuário).", fix="Adicionar filtro obrigatório por tenant_id/owner_id definido pela sessão no servidor.", context=r"(?i)(vector|embedding|retriev|pinecone|qdrant|chroma|weaviate|similarity)"),

    # --- Rastreadores / cookies ----------------------------------------------
    dict(id="TRACKER", sev="MÉDIO", cat="Cookies/rastreamento", rx=r"(?i)(gtag\(|googletagmanager\.com|google-analytics\.com|fbq\(|connect\.facebook\.net|static\.hotjar\.com|hotjar|clarity\.ms|analytics\.tiktok\.com|ttq\.|snap\.licdn\.com|_linkedin_partner_id|doubleclick\.net|mixpanel|amplitude|posthog|segment\.(com|io)|analytics\.track\(|fullstory|logrocket|mouseflow|smartlook|@vercel/analytics|plausible\.io|umami)",
         ck="CON-05", art="art. 7º, I; Guia de Cookies ANPD", msg="Rastreador/analytics detectado — deve carregar só após consentimento (exceto se estritamente necessário).", fix="Condicionar ao gestor de consentimento com bloqueio prévio; listar na política de cookies.", aggregate=True),
    dict(id="SESSION-REPLAY", sev="ALTO", cat="Cookies/rastreamento", rx=r"(?i)(hotjar|clarity\.ms|fullstory|logrocket|mouseflow|smartlook|session_?replay|sessionReplay|rrweb)",
         ck="CON-05", art="arts. 6º, III; 46", msg="Gravação de sessão/heatmap pode capturar dados digitados.", fix="Mascarar todos os inputs, excluir páginas sensíveis, carregar só com consentimento.", aggregate=True),
    dict(id="COOKIE-INSECURE", sev="MÉDIO", cat="Segurança", rx=r"(?i)(httpOnly|httponly|secure)\s*[:=]\s*(false|False|0)\b", ck="SEG-13", art="art. 46",
         msg="Cookie configurado sem HttpOnly/Secure.", fix="Usar HttpOnly, Secure e SameSite em cookies de sessão."),
    dict(id="COOKIE-JS", sev="BAIXO", cat="Cookies/rastreamento", rx=r"document\.cookie\s*=", ck="CON-05", art="Guia de Cookies ANPD",
         msg="Cookie gravado via JavaScript (verifique finalidade e consentimento).", fix="Classificar o cookie; se não for necessário, condicionar ao consentimento."),

    # --- BaaS / autorização ---------------------------------------------------
    dict(id="RLS-OPEN-POLICY", sev="CRÍTICO", cat="Controle de acesso", rx=r"(?i)\busing\s*\(\s*true\s*\)|with\s+check\s*\(\s*true\s*\)", ck="SEG-03", art="art. 46",
         msg="Policy RLS permissiva (USING (true)) — qualquer usuário acessa todas as linhas.", fix="Restringir por auth.uid()/tenant."),
    dict(id="FIREBASE-OPEN", sev="CRÍTICO", cat="Controle de acesso", rx=r"(?i)allow\s+(read|write|read,\s*write|write,\s*read)\s*:\s*if\s+(true|request\.time\s*<)", ck="SEG-03", art="art. 46",
         msg="Regra Firebase aberta (pública ou temporária).", fix="Exigir request.auth e dono do documento."),
    dict(id="STORAGE-PUBLIC", sev="ALTO", cat="Controle de acesso", rx=r"(?i)(getPublicUrl\(|public-read|ACL\s*[:=]\s*['\"]public|\bpublic\s*:\s*true\b.*bucket|bucket.*\bpublic\s*:\s*true\b|makePublic\(\))",
         ck="SEG-08", art="art. 46", msg="Arquivos possivelmente públicos (bucket/URL pública).", fix="Bucket privado + URL assinada com expiração para documentos pessoais."),
    dict(id="DEBUG-ON", sev="MÉDIO", cat="Segurança", rx=r"(?i)^\s*(DEBUG\s*=\s*True|APP_DEBUG\s*=\s*true|app\.debug\s*=\s*True|FLASK_DEBUG\s*=\s*1)", ck="SEG-04", art="art. 46",
         msg="Modo debug ativo (pode expor dados em erros).", fix="Desativar em produção; mensagens de erro genéricas."),
    dict(id="ERR-LEAK", sev="BAIXO", cat="Segurança", rx=r"(?i)res\.(status\(\s*5\d\d\s*\)\.)?(json|send)\(\s*(err|error|e)\s*\)", ck="SEG-04", art="art. 46",
         msg="Objeto de erro retornado ao cliente (pode vazar dados/stack).", fix="Retornar mensagem genérica e logar o erro internamente com redação."),

    # --- Transporte -----------------------------------------------------------
    dict(id="HTTP-PLAIN", sev="BAIXO", cat="Segurança", rx=r"http://(?!localhost|127\.0\.0\.1|0\.0\.0\.0|\[::1\]|www\.w3\.org|schemas\.|xmlns|json-schema\.org|example\.|[a-z0-9-]+\.local\b|host\.docker\.internal)[a-z0-9.-]+\.[a-z]{2,}",
         ck="SEG-07", art="art. 46", msg="URL sem TLS (http://).", fix="Usar https:// para qualquer tráfego com dados.", flags=re.I),
]

# Sinais positivos (presença em qualquer arquivo)
SIGNALS = {
    "Política de privacidade (página/arquivo)": r"(?i)(pol[ií]tica[-_ ]de[-_ ]privacidade|privacy[-_ ]policy|/privacidade|/privacy)",
    "Encarregado/DPO mencionado": r"(?i)(encarregado|\bdpo\b|data protection officer)",
    "Gestor de consentimento de cookies": r"(?i)(cookieconsent|vanilla-cookieconsent|klaro|onetrust|cookiebot|osano|cookieyes|consentmanager|usercentrics|iubenda|gtag\(['\"]consent['\"])",
    "Registro de consentimento": r"(?i)(consent_?records?|consentimentos?\b|consent_?log|user_?consents?)",
    "Exclusão de conta": r"(?i)(delete_?account|deleteAccount|excluir_?conta|deleteUser|delete_?user|account/delete|/me['\"]?\s*,?\s*.*delete|router\.delete\(['\"]/me)",
    "Exportação/portabilidade de dados": r"(?i)(export_?(my_?)?data|exportar_?dados|data_?export|portabilidade|data_?portability|/me/export|download_?my_?data)",
    "Redação/mascaramento de PII": r"(?i)(redact|presidio|mask_?cpf|maskCpf|mascarar|anonymi[sz]e|pseudonymi[sz]e|scrub)",
    "Retenção/expurgo automático": r"(?i)(retention|reten[cç][aã]o|purge|expurgo|ttl\b|expire_?after|cleanup_?old|delete_?older)",
    "Hash de senha forte": r"(?i)(argon2|bcrypt|scrypt|password_hash\(|make_password|PasswordHasher)",
    "RLS habilitado (Supabase/Postgres)": r"(?i)enable\s+row\s+level\s+security",
    "Rate limiting": r"(?i)(rate_?limit|ratelimit|express-rate-limit|slowapi|throttle)",
    "Cabeçalhos de segurança (helmet/CSP)": r"(?i)(helmet\(|content-security-policy|SECURE_HSTS|Strict-Transport-Security)",
    "Revisão de decisão automatizada": r"(?i)(review_?automated|revis[aã]o.*(decis|automat)|human_?review|appeal)",
}

CPF_RX = re.compile(r"\b(\d{3})\.?(\d{3})\.?(\d{3})-?(\d{2})\b")
EMAIL_RX = re.compile(r"\b[\w.+-]+@([\w-]+\.)+[A-Za-z]{2,}\b")
REAL_MAIL_DOMAINS = re.compile(r"@(gmail|hotmail|outlook|yahoo|uol|bol|terra|icloud|live|msn)\.", re.I)


def cpf_valid(digits: str) -> bool:
    if len(digits) != 11 or digits == digits[0] * 11:
        return False
    nums = [int(d) for d in digits]
    for i in (9, 10):
        s = sum(nums[k] * ((i + 1) - k) for k in range(i))
        dv = (s * 10) % 11
        if dv == 10:
            dv = 0
        if dv != nums[i]:
            return False
    return True


def mask(text: str) -> str:
    text = CPF_RX.sub(lambda m: f"{m.group(1)}.***.***-{m.group(4)}", text)
    text = EMAIL_RX.sub(lambda m: m.group(0)[0] + "***@" + m.group(0).split("@", 1)[1], text)
    text = re.sub(r"(sk-(?:proj-|ant-)?|AKIA|AIza|sk_live_|rk_live_)([A-Za-z0-9_\-]{4})[A-Za-z0-9_\-]+", r"\1\2…[REDACTED]", text)
    text = re.sub(r"(?i)((password|passwd|senha|secret|api_?key|token)\s*[:=]\s*[\"'])([^\"']{2})[^\"']*([\"'])", r"\1\3…[REDACTED]\4", text)
    text = text.strip()
    return text[:180] + ("…" if len(text) > 180 else "")


def is_client_file(path: str) -> bool:
    p = path.replace("\\", "/").lower()
    client_hints = ("/components/", "/pages/", "/app/", "/src/client", "/public/", "/frontend/", "/web/", "/ui/", "/views/", "/screens/", "/mobile/", ".tsx", ".jsx", ".vue", ".svelte")
    server_hints = ("/api/", "/server/", "/backend/", "/functions/", "/supabase/functions/", "/edge/", "route.ts", "route.js", ".server.", "/actions/", "middleware", "/lib/server", "/scripts/")
    if any(h in p for h in server_hints):
        return False
    return any(h in p for h in client_hints) or p.endswith((".env.local", ".env"))


def iter_files(root: str, include_tests: bool, max_kb: int):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d == ".github" or (d not in SKIP_DIRS and not d.startswith("."))]
        for fn in filenames:
            if fn in SKIP_FILES or fn == "lgpd_scan.py" or fn.endswith((".min.js", ".min.css", ".map", ".snap")):
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, root).replace("\\", "/")
            low = fn.lower()
            ext = os.path.splitext(low)[1]
            is_env = low.startswith(".env")
            is_rules = low in ("firestore.rules", "storage.rules", "database.rules.json")
            if not (ext in CODE_EXT or is_env or is_rules):
                continue
            if not include_tests and TEST_HINT.search(rel):
                continue
            try:
                if os.path.getsize(full) > max_kb * 1024:
                    continue
            except OSError:
                continue
            yield full, rel


def scan(root: str, include_tests: bool = False, max_kb: int = 512):
    findings = []
    agg = defaultdict(list)  # regras agregadas: id -> [(rel, line)]
    inventory = {"comum": Counter(), "sensível": Counter()}
    inventory_files = defaultdict(set)
    signals = {k: [] for k in SIGNALS}
    compiled = []
    for r in RULES:
        compiled.append((r, re.compile(r["rx"], r.get("flags", 0)), re.compile(r["context"]) if r.get("context") else None))
    pii_rx = {k: re.compile(v, re.I) for k, v in PII_FIELDS.items()}
    sens_rx = {k: re.compile(v, re.I) for k, v in SENSITIVE_FIELDS.items()}
    sig_rx = {k: re.compile(v) for k, v in SIGNALS.items()}
    files_scanned = 0
    sql_tables, sql_rls = Counter(), Counter()

    for full, rel in iter_files(root, include_tests, max_kb):
        try:
            with open(full, encoding="utf-8", errors="ignore") as fh:
                content = fh.read()
        except OSError:
            continue
        files_scanned += 1
        low_rel = rel.lower().replace("\\", "/")
        is_example = any(x in low_rel for x in (".example", ".sample", ".template", "example.", "sample."))
        is_env = os.path.basename(low_rel).startswith(".env")
        is_schema = low_rel.endswith((".sql", ".prisma", ".graphql", ".gql")) or any(
            x in low_rel for x in ("model", "schema", "entity", "entities", "migration", "types", "dto", "form", "serializer"))
        client = is_client_file(rel)
        lines = content.splitlines()

        for key, rx in sig_rx.items():
            if len(signals[key]) < 3 and rx.search(content):
                signals[key].append(rel)

        if low_rel.endswith(".sql"):
            sql_tables[rel] += len(re.findall(r"(?i)\bcreate\s+table\b", content))
            sql_rls[rel] += len(re.findall(r"(?i)enable\s+row\s+level\s+security", content))

        for i, line in enumerate(lines, 1):
            if len(line) > 2000:
                line = line[:2000]
            stripped = line.strip()

            # inventário (apenas arquivos com cara de schema/modelo/formulário)
            if is_schema:
                for cat, rx in pii_rx.items():
                    if rx.search(line):
                        inventory["comum"][cat] += 1
                        inventory_files[("comum", cat)].add(rel)
                for cat, rx in sens_rx.items():
                    if rx.search(line):
                        inventory["sensível"][cat] += 1
                        inventory_files[("sensível", cat)].add(rel)

            # CPF real (válido) em código/fixtures
            for m in CPF_RX.finditer(line):
                digits = "".join(m.groups())
                if cpf_valid(digits) and not re.search(r"(?i)(regex|pattern|mask|placeholder|exemplo|example|format)", line):
                    findings.append(dict(id="DATA-REAL-CPF", sev="ALTO", cat="Dados reais no código", file=rel, line=i,
                                         snippet=mask(line), ck="SEG-10", art="arts. 6º, III; 46",
                                         msg="CPF com dígitos verificadores válidos no código/fixtures (pode ser dado real).",
                                         fix="Substituir por dados sintéticos; se for real, remover do histórico e avaliar incidente."))
            if REAL_MAIL_DOMAINS.search(line) and EMAIL_RX.search(line) and not is_example:
                if re.search(r"(?i)(seed|fixture|mock|fake|dump|backup|export|\.csv|\.json)", low_rel):
                    findings.append(dict(id="DATA-REAL-EMAIL", sev="MÉDIO", cat="Dados reais no código", file=rel, line=i,
                                         snippet=mask(line), ck="SEG-10", art="arts. 6º, III; 46",
                                         msg="E-mail de provedor pessoal em seed/fixture/dump (pode ser dado real).",
                                         fix="Usar e-mails sintéticos (@example.com)."))

            for rule, rx, ctx in compiled:
                if not rx.search(line):
                    continue
                if rule.get("placeholder_check") and PLACEHOLDER.search(line):
                    continue
                if rule["id"].startswith("SECRET") and (is_example or PLACEHOLDER.search(line)):
                    continue
                if rule.get("only_client") and not (client or (is_env and "public" in line.lower())):
                    continue
                if ctx and not ctx.search(content):
                    continue
                if rule["id"] == "HTTP-PLAIN" and (stripped.startswith(("//", "#", "*", "<!--")) or low_rel.endswith((".md", ".xml"))):
                    continue
                if rule["id"] == "DEBUG-ON" and is_example:
                    continue
                if rule.get("aggregate"):
                    agg[rule["id"]].append((rel, i))
                    continue
                sev = rule["sev"]
                if is_env and rule["id"].startswith("SECRET") and not client:
                    sev = "ALTO"  # segredo em .env: grave se versionado; confirme com git ls-files
                findings.append(dict(id=rule["id"], sev=sev, cat=rule["cat"], file=rel, line=i, snippet=mask(line),
                                     ck=rule["ck"], art=rule["art"], msg=rule["msg"], fix=rule["fix"]))

    # Regras agregadas viram um achado por regra
    for rid, locs in agg.items():
        rule = next(r for r in RULES if r["id"] == rid)
        files = sorted({f for f, _ in locs})
        findings.append(dict(id=rid, sev=rule["sev"], cat=rule["cat"], file=files[0], line=locs[0][1],
                             snippet=f"{len(locs)} ocorrência(s) em {len(files)} arquivo(s): " + ", ".join(files[:8]) + (" …" if len(files) > 8 else ""),
                             ck=rule["ck"], art=rule["art"], msg=rule["msg"], fix=rule["fix"]))

    # Tabelas SQL sem RLS (heurística Supabase/Postgres)
    total_tables = sum(sql_tables.values())
    total_rls = sum(sql_rls.values())
    uses_supabase = bool(signals["RLS habilitado (Supabase/Postgres)"]) or any("supabase" in f.lower() for f in sql_tables)
    if total_tables and total_rls < total_tables and uses_supabase:
        findings.append(dict(id="RLS-MISSING", sev="CRÍTICO", cat="Controle de acesso", file=next(iter(sql_tables)), line=1,
                             snippet=f"{total_tables} CREATE TABLE vs {total_rls} ENABLE ROW LEVEL SECURITY nas migrations",
                             ck="SEG-03", art="art. 46",
                             msg="Há tabelas criadas sem RLS habilitado (Supabase expõe tabelas via API).",
                             fix="Habilitar RLS em todas as tabelas do schema público e criar policies por usuário/tenant."))

    # Lacunas derivadas
    gaps = []
    has_tracker = "TRACKER" in agg
    if has_tracker and not signals["Gestor de consentimento de cookies"]:
        findings.append(dict(id="CONSENT-MISSING", sev="ALTO", cat="Cookies/rastreamento", file="(projeto)", line=0,
                             snippet="rastreadores detectados e nenhum gestor de consentimento encontrado", ck="CON-05",
                             art="art. 7º, I; Guia de Cookies ANPD",
                             msg="Rastreadores sem mecanismo de consentimento aparente.",
                             fix="Implementar banner com bloqueio prévio e opção Rejeitar no primeiro nível."))
    if inventory["comum"] or inventory["sensível"]:
        if not signals["Exclusão de conta"]:
            gaps.append(("DIR-04", "ALTO", "Nenhum fluxo de exclusão de conta encontrado (art. 18, VI)."))
        if not signals["Exportação/portabilidade de dados"]:
            gaps.append(("DIR-05", "MÉDIO", "Nenhuma exportação de dados do titular encontrada (arts. 18, II e V; 19)."))
        if not signals["Política de privacidade (página/arquivo)"]:
            gaps.append(("TRA-01", "ALTO", "Nenhuma página/link de política de privacidade encontrado (art. 9º)."))
        if not signals["Encarregado/DPO mencionado"]:
            gaps.append(("GOV-02", "ALTO", "Encarregado/DPO não mencionado no código/site (art. 41, §1º)."))
        if not signals["Retenção/expurgo automático"]:
            gaps.append(("RET-02", "MÉDIO", "Nenhuma rotina de retenção/expurgo aparente (art. 15)."))
    if inventory["sensível"]:
        gaps.append(("MAP-03", "ALTO", "Campos de dados SENSÍVEIS detectados: confirmar base do art. 11 e elaborar RIPD."))
    if "AI-PROVIDER" in agg and not signals["Redação/mascaramento de PII"]:
        gaps.append(("IA-02", "MÉDIO", "IA integrada sem redação/mascaramento de PII aparente antes do envio ao modelo."))
    if "AI-PROVIDER" in agg:
        gaps.append(("IA-01", "INFO", "Confirmar contrato, retenção, uso para treino e país de cada provedor de IA."))

    findings.sort(key=lambda f: (SEV_ORDER.index(f["sev"]), f["cat"], f["file"], f["line"]))
    return dict(
        tool="lgpd_scan", version=VERSION, date=date.today().isoformat(), root=os.path.abspath(root),
        files_scanned=files_scanned, findings=findings,
        summary=dict(Counter(f["sev"] for f in findings)),
        inventory={k: dict(v) for k, v in inventory.items()},
        inventory_files={f"{a}:{b}": sorted(s)[:10] for (a, b), s in inventory_files.items()},
        signals={k: v for k, v in signals.items()},
        gaps=[dict(ck=c, sev=s, msg=m) for c, s, m in gaps],
    )


def to_markdown(res: dict) -> str:
    out = []
    out.append(f"# Triagem LGPD automática — {os.path.basename(res['root']) or res['root']}")
    out.append("")
    out.append(f"Data: {res['date']} · Arquivos analisados: {res['files_scanned']} · lgpd_scan v{res['version']}")
    out.append("")
    out.append("> Triagem heurística. **Confirme cada achado lendo o código** antes de incluí-lo no relatório. "
               "Dados pessoais e segredos estão mascarados.")
    out.append("")
    out.append("## Resumo")
    out.append("")
    out.append("| Severidade | Qtde |")
    out.append("|---|---|")
    for s in SEV_ORDER:
        out.append(f"| {s} | {res['summary'].get(s, 0)} |")
    out.append("")

    out.append("## Inventário de dados pessoais (por nomes de campos em schemas/modelos/forms)")
    out.append("")
    if not res["inventory"]["comum"] and not res["inventory"]["sensível"]:
        out.append("Nenhum campo pessoal reconhecido. Verifique manualmente (nomes podem ser diferentes).")
    else:
        out.append("| Tipo | Categoria | Ocorrências | Exemplos de arquivos |")
        out.append("|---|---|---|---|")
        for tipo in ("sensível", "comum"):
            for cat, n in sorted(res["inventory"][tipo].items(), key=lambda x: -x[1]):
                files = res["inventory_files"].get(f"{tipo}:{cat}", [])
                label = "**SENSÍVEL**" if tipo == "sensível" else "comum"
                out.append(f"| {label} | {cat} | {n} | {', '.join(f'`{f}`' for f in files[:4])} |")
    out.append("")

    out.append("## Achados")
    out.append("")
    if not res["findings"]:
        out.append("Nenhum achado automático. Isso **não** significa conformidade — aplique o checklist.")
    for s in SEV_ORDER:
        group = [f for f in res["findings"] if f["sev"] == s]
        if not group:
            continue
        out.append(f"### {s} ({len(group)})")
        out.append("")
        for f in group:
            loc = f"`{f['file']}:{f['line']}`" if f["line"] else f"`{f['file']}`"
            out.append(f"- **[{f['ck']}] {f['msg']}** — {loc}")
            out.append(f"  - Trecho: `{f['snippet'].replace('`', ' ')}`")
            out.append(f"  - Norma: {f['art']} · Correção: {f['fix']}")
        out.append("")

    out.append("## Lacunas prováveis")
    out.append("")
    if res["gaps"]:
        for g in res["gaps"]:
            out.append(f"- [{g['sev']}] **{g['ck']}** — {g['msg']}")
    else:
        out.append("Nenhuma lacuna derivada.")
    out.append("")

    out.append("## Sinais de conformidade encontrados")
    out.append("")
    out.append("| Sinal | Encontrado em |")
    out.append("|---|---|")
    for k, v in res["signals"].items():
        out.append(f"| {k} | {', '.join(f'`{x}`' for x in v) if v else '— não encontrado'} |")
    out.append("")
    out.append("## Próximos passos")
    out.append("")
    out.append("1. Confirmar ou descartar cada achado CRÍTICO/ALTO lendo o código.")
    out.append("2. Aplicar `references/12-checklist-auditoria.md` aos itens que o scanner não cobre (governança, documentos, contratos).")
    out.append("3. Preencher `templates/relatorio-auditoria.md`.")
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Triagem estática de riscos LGPD (skill lgpd-brasil).")
    ap.add_argument("root", nargs="?", default=".", help="raiz do projeto")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--out", help="arquivo de saída (padrão: stdout)")
    ap.add_argument("--fail-on", choices=["critico", "alto"], help="código de saída 2 se houver achados nesse nível ou acima (para CI)")
    ap.add_argument("--include-tests", action="store_true", help="incluir pastas/arquivos de teste")
    ap.add_argument("--max-kb", type=int, default=512, help="ignorar arquivos maiores que N KB")
    ap.add_argument("--version", action="version", version=f"lgpd_scan {VERSION}")
    a = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")  # console do Windows
        except Exception:
            pass

    if not os.path.isdir(a.root):
        print(f"Erro: diretório não encontrado: {a.root}", file=sys.stderr)
        return 1
    res = scan(a.root, a.include_tests, a.max_kb)
    text = json.dumps(res, ensure_ascii=False, indent=2) if a.format == "json" else to_markdown(res)
    if a.out:
        with open(a.out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        print(f"Relatório salvo em {a.out} — " + ", ".join(f"{s}: {res['summary'].get(s, 0)}" for s in SEV_ORDER))
    else:
        print(text)
    if a.fail_on:
        levels = SEV_ORDER[: (1 if a.fail_on == "critico" else 2)]
        if any(f["sev"] in levels for f in res["findings"]):
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
