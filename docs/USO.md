# Como usar a skill lgpd-brasil

## Visão geral

A skill ativa sozinha quando você fala de LGPD, privacidade, dados pessoais, cookies, consentimento, vazamento etc. Você também pode chamá-la diretamente: `/lgpd-brasil` (Claude Code) ou `$lgpd-brasil` (Codex).

Ela trabalha em **5 modos**:

| Modo | Para quê | Resultado |
|---|---|---|
| **A — Auditoria** | descobrir o nível de conformidade | `LGPD-AUDITORIA-AAAA-MM-DD.md` com nota por domínio, achados com evidência e plano de ação |
| **B — Implementação** | corrigir o que a auditoria achou | código alterado + relatório atualizado com status |
| **C — Verificação de PR** | revisar uma mudança antes do merge | lista de bloqueadores e sugestões com artigo citado |
| **D — Documentação** | gerar documentos a partir do código | política de privacidade, ROPA, RIPD, LIA, DPA, plano de incidente, política de IA |
| **E — Incidente** | responder a vazamento/incidente | roteiro de contenção, avaliação de risco, rascunhos de comunicação à ANPD e titulares (prazo: 3 dias úteis) |

## Exemplos de pedidos

### Auditoria
```
Faça uma auditoria LGPD completa deste projeto. É um SaaS B2B de RH que usa a API da OpenAI.
```
```
Rode só o scanner LGPD e me mostre os 5 problemas mais graves.
```
```
Audite apenas a parte de IA (chat + RAG) quanto à LGPD.
```

O agente vai: fazer até 5 perguntas sobre o negócio → rodar o scanner → ler schemas e integrações → aplicar o checklist → pontuar → salvar o relatório.

### Implementação
```
Implemente as correções CRÍTICAS do relatório LGPD-AUDITORIA-2026-12-16.md.
```
```
Crie o fluxo de exclusão de conta que apague também embeddings, conversas e dados no Stripe/Resend.
```
```
Adicione um banner de cookies com bloqueio prévio do GA4 e do Meta Pixel.
```
```
Coloque redação de CPF/e-mail/telefone antes de enviar o texto ao LLM.
```

### Verificação de PR
```
Revise o diff atual quanto à LGPD.
```
```
Esta feature nova coleta data de nascimento e localização. O que preciso ajustar?
```

### Documentação
```
Gere a política de privacidade a partir do código e do ROPA. Empresa: ACME Ltda, encarregado: fulano@acme.com.br.
```
```
Monte o ROPA deste sistema.
```
```
Preciso de um RIPD para o módulo de triagem de currículos com IA.
```

### Incidente
```
Descobrimos que o bucket de documentos estava público há 2 semanas. O que faço?
```

## Scanner automático

Roda sem instalar nada além do Python 3.8+:

```bash
# Markdown no terminal
python <pasta-da-skill>/scripts/lgpd_scan.py .

# Salvar relatório
python <pasta-da-skill>/scripts/lgpd_scan.py . --out lgpd-scan.md

# JSON (para integrar com outras ferramentas)
python <pasta-da-skill>/scripts/lgpd_scan.py . --format json --out lgpd-scan.json

# Incluir pastas de teste (padrão: ignoradas)
python <pasta-da-skill>/scripts/lgpd_scan.py . --include-tests
```

`<pasta-da-skill>` = onde a skill foi instalada, ex.: `~/.claude/skills/lgpd-brasil`.

O que detecta:

| Categoria | Exemplos |
|---|---|
| Inventário | CPF, RG, e-mail, telefone, endereço, nascimento, financeiro, IP/device; **sensíveis**: saúde, biometria, raça, religião, política, vida sexual, genético, menores |
| Segredos | chaves OpenAI/Anthropic/Google/AWS/Stripe, chaves privadas, `service_role` no cliente, variáveis `NEXT_PUBLIC_*`/`VITE_*` com segredo |
| Logs | `console.log`/`print`/`logger` com CPF, e-mail, senha, token, body, prompt |
| IA | provedores de LLM, `dangerouslyAllowBrowser`, tracing de LLM, vetores, busca vetorial sem filtro |
| Acesso | Supabase sem RLS / `USING (true)`, Firebase com regras abertas, buckets públicos, debug ligado |
| Cookies | GA/GTM, Meta Pixel, Hotjar, Clarity, TikTok, LinkedIn, Mixpanel, PostHog, session replay — e ausência de gestor de consentimento |
| Criptografia | MD5/SHA para senha, MD5/SHA-1 em geral, http:// |
| Dados reais | CPFs com dígito verificador válido e e-mails pessoais em seeds/fixtures/dumps |
| Lacunas | sem exclusão de conta, sem exportação, sem política, sem encarregado, sem retenção |

Limitações: é heurístico (regex). Gera falsos positivos e não enxerga regras configuradas só no painel (ex.: RLS criado pelo dashboard do Supabase). A skill instrui o agente a confirmar cada achado lendo o código.

### Em CI (GitHub Actions)

```yaml
# .github/workflows/lgpd.yml
name: LGPD scan
on: [pull_request]
jobs:
  lgpd:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.12" }
      - run: git clone --depth 1 https://github.com/uaisystems/LGPDBRASIL.git /tmp/lgpd
      - run: python /tmp/lgpd/skills/lgpd-brasil/scripts/lgpd_scan.py . --out lgpd-scan.md --fail-on critico
      - if: always()
        uses: actions/upload-artifact@v4
        with: { name: lgpd-scan, path: lgpd-scan.md }
```

`--fail-on critico` falha o job (código 2) se houver achado CRÍTICO; `--fail-on alto` inclui ALTO.

## Como ler o relatório

- **Nível por domínio:** Baixo (0–33%), Moderado (34–66%), Alto (67–100%).
- **Severidade:** CRÍTICO (exposição ativa ou dado sensível sem base) → corrigir hoje; ALTO → nesta sprint; MÉDIO → no trimestre; BAIXO → melhoria.
- **Não verificado:** item que depende do negócio ou de acesso que o agente não tem. Responda às perguntas e peça para reavaliar.

## Boas práticas de uso

1. Rode a auditoria **antes** de lançar e a cada mudança relevante (nova integração, IA nova, novo tipo de dado).
2. Ative o Fluxo C (revisão de PR) para features que tocam dados pessoais.
3. Guarde os relatórios: eles provam governança e **reduzem sanções** (art. 52, §1º, VIII e IX).
4. Dê ao agente o contexto do negócio (quem é o cliente, se há menores, onde ficam os servidores) — o código não responde tudo.
5. Valide documentos com o encarregado/jurídico antes de publicar.

## Perguntas frequentes

**A skill substitui um DPO ou advogado?** Não. Ela acelera o diagnóstico técnico e a documentação.

**Envia meu código para algum lugar?** A skill em si não envia nada; o scanner roda localmente. O agente que você usa (Claude, Codex etc.) segue a política de dados do próprio fornecedor.

**Funciona com projetos que não são em JavaScript/Python?** Sim. O checklist é agnóstico; o scanner cobre JS/TS, Python, PHP, Ruby, Java/Kotlin, Go, C#, Dart, SQL, Prisma, Firebase rules, HTML e configs.

**A lei mudou. Como atualizo?** `git pull` no repositório (ou rode o instalador de novo). Itens com status incerto estão em `references/fontes.md`.
