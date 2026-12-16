# 04 — Segurança técnica (arts. 46 a 49)

**Art. 46:** agentes devem adotar medidas de segurança, técnicas e administrativas, aptas a proteger dados de acessos não autorizados e de situações acidentais ou ilícitas de destruição, perda, alteração, comunicação ou difusão. **§2º:** desde a concepção até a execução (privacy by design).
**Art. 47:** todos que intervêm no tratamento (inclusive após o término) devem garantir a segurança.
**Art. 49:** sistemas devem ser estruturados para atender requisitos de segurança, padrões de boas práticas e governança e princípios gerais.

A lei não lista controles; a régua é "medidas aptas", proporcional ao risco, ao estado da técnica, à natureza dos dados e ao porte. Referências práticas: Guia de Segurança da Informação para Agentes de Pequeno Porte (ANPD), ISO/IEC 27001/27002/27701, OWASP ASVS, OWASP Top 10 e OWASP Top 10 for LLM Applications, CIS Controls.

## Controles mínimos (baseline) por camada

### Identidade e acesso
- [ ] Senhas com hash forte e lento: **Argon2id**, **bcrypt** (cost ≥ 12) ou **scrypt**. Proibido: MD5, SHA-1, SHA-256 puro, criptografia reversível de senha.
- [ ] MFA para administradores, suporte e qualquer acesso a produção/painéis com dados pessoais.
- [ ] Controle de acesso por recurso (dono/tenant) em **toda** rota — teste de IDOR.
- [ ] Menor privilégio: papéis (RBAC/ABAC); contas de serviço separadas por função.
- [ ] Sessões: cookies `HttpOnly`, `Secure`, `SameSite=Lax/Strict`; expiração e revogação; rotação após login.
- [ ] Rate limit contra força bruta e enumeração de usuários (mensagens de erro genéricas).
- [ ] Revisão periódica de acessos; desligamento remove acesso no mesmo dia.

### Dados
- [ ] TLS 1.2+ em tudo (inclusive entre serviços e com o banco); HSTS no site.
- [ ] Criptografia em repouso (disco/banco/bucket) ativa — confirmar no provedor.
- [ ] Criptografia em nível de campo para dados sensíveis e documentos (CPF, saúde, biometria, documentos de identidade), chaves em KMS/Vault, nunca no código.
- [ ] Buckets/storage **privados** por padrão; URLs assinadas com expiração.
- [ ] **Sem dados reais em dev/teste/staging**; usar dados sintéticos ou anonimizados.
- [ ] Mascaramento em telas de suporte/admin (`***.456.789-**`).
- [ ] Backups criptografados, testados e com retenção definida.

### Segredos
- [ ] Nenhum segredo no repositório (chaves de API, senhas de banco, tokens).
- [ ] Nenhuma chave privilegiada no frontend/app mobile (ex.: `service_role` do Supabase, chave secreta do Stripe, chave de LLM).
- [ ] Rotação imediata de qualquer segredo que já esteve em commit (apagar do histórico não basta).
- [ ] Varredura automatizada (gitleaks, trufflehog, secret scanning do GitHub).

### Logs e observabilidade
- [ ] **Não logar dados pessoais desnecessários**: CPF, senha, token, cartão, corpo completo de requisições, prompts com dados de usuários.
- [ ] Redação automática no logger (campos sensíveis → `[REDACTED]`).
- [ ] Log de **acesso** a dados pessoais por administradores (quem viu o quê e quando).
- [ ] Retenção de logs definida (ex.: 90 dias para logs técnicos; 6 meses para registros de acesso a aplicações exigidos pelo Marco Civil, art. 15).
- [ ] Ferramentas de erro/APM/replay (Sentry, Datadog, LogRocket, Hotjar, Clarity) configuradas para não capturar PII (scrubbing, mascarar inputs).

### Aplicação
- [ ] Validação de entrada e proteção contra injeção (SQL/NoSQL/comando), XSS, CSRF, SSRF.
- [ ] Cabeçalhos de segurança (CSP, X-Content-Type-Options, frame-ancestors).
- [ ] Upload: validar tipo/tamanho, armazenar fora do webroot, varredura de malware quando aplicável.
- [ ] Dependências atualizadas e auditadas (npm audit, pip-audit, Dependabot).
- [ ] Erros sem stack trace ou dados para o usuário final.
- [ ] Paginação e limites em endpoints de listagem (evitar extração em massa).

### Infraestrutura
- [ ] Banco sem acesso público direto (rede privada/allowlist).
- [ ] BaaS: **RLS ativo em todas as tabelas** (Supabase/Postgres); regras do Firestore/Storage sem `if true`.
- [ ] WAF/proteção contra DDoS quando exposto.
- [ ] Patches de SO/containers; imagens mínimas.
- [ ] Alertas para acessos anômalos e leitura em volume incomum.

### Organizacional (administrativo)
- [ ] Política de segurança da informação e de uso aceitável (inclui uso de IA por colaboradores).
- [ ] Termos de confidencialidade (NDA) para quem acessa dados.
- [ ] Treinamento periódico (phishing, manuseio de dados, uso de IA).
- [ ] Plano de resposta a incidentes testado (ver `05-incidentes.md`).
- [ ] Contratos com operadores exigindo segurança equivalente (`templates/dpa-operador.md`).
- [ ] Pentest/varredura periódica, especialmente antes de lançamentos.

## Snippets de referência

### Redação de PII em logs (Node.js / pino)

```js
import pino from "pino";
export const logger = pino({
  redact: {
    paths: ["*.cpf", "*.cnpj", "*.password", "*.senha", "*.token", "*.email",
            "*.telefone", "*.phone", "*.cardNumber", "req.headers.authorization",
            "req.headers.cookie"],
    censor: "[REDACTED]",
  },
});
```

### Redação de PII em logs (Python / logging)

```python
import logging, re
CPF = re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")

class PiiFilter(logging.Filter):
    def filter(self, record):
        msg = CPF.sub("[CPF]", record.getMessage())
        record.msg, record.args = EMAIL.sub("[EMAIL]", msg), ()
        return True

for h in logging.getLogger().handlers:
    h.addFilter(PiiFilter())
```

### Hash de senha

```js
// Node: npm i argon2
import argon2 from "argon2";
const hash = await argon2.hash(password, { type: argon2.argon2id });
const ok = await argon2.verify(hash, password);
```

```python
# Python: pip install argon2-cffi
from argon2 import PasswordHasher
ph = PasswordHasher()
h = ph.hash(password)
ph.verify(h, password)
```

### Mascaramento para exibição

```ts
export const maskCpf = (cpf: string) =>
  cpf.replace(/\D/g, "").replace(/^(\d{3})\d{6}(\d{2})$/, "$1.***.***-$2");
export const maskEmail = (e: string) =>
  e.replace(/^(.)(.*)(@.*)$/, (_m, a, b, c) => a + "*".repeat(Math.min(b.length, 5)) + c);
```

### Supabase — RLS mínimo

```sql
ALTER TABLE public.profiles ENABLE ROW LEVEL SECURITY;
CREATE POLICY "own_profile_select" ON public.profiles
  FOR SELECT USING (auth.uid() = user_id);
CREATE POLICY "own_profile_update" ON public.profiles
  FOR UPDATE USING (auth.uid() = user_id) WITH CHECK (auth.uid() = user_id);
```

### Firestore — regra mínima

```
rules_version = '2';
service cloud.firestore {
  match /databases/{db}/documents {
    match /users/{uid} {
      allow read, write: if request.auth != null && request.auth.uid == uid;
    }
  }
}
```

## Retenção e eliminação automática (arts. 15 e 16)

- Tabela de temporalidade por categoria de dado (no ROPA).
- Job agendado de expurgo com log de execução.
- Exemplos: contas inativas há X meses → aviso → anonimização; leads não convertidos → exclusão em 12 meses; logs técnicos → 90 dias; conversas com IA → conforme política (ex.: 30 dias) ou até o usuário apagar.
