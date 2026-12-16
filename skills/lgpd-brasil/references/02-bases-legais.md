# 02 — Bases legais (arts. 7º, 11 e 14)

Todo tratamento precisa de **uma** base legal por finalidade, escolhida **antes** de começar e registrada no ROPA. Trocar de base depois (ex.: consentimento foi revogado → "agora é legítimo interesse") é sinal de irregularidade.

## Dados pessoais comuns — art. 7º (10 hipóteses)

| Inciso | Base | Uso típico em software | Cuidados |
|---|---|---|---|
| I | Consentimento do titular | marketing por e-mail, cookies não essenciais, uso de dados para treinar IA, perfil público opcional | livre, informado, inequívoco, por finalidade; revogável a qualquer momento por procedimento gratuito e facilitado (art. 8º, §5º); ônus da prova é do controlador (art. 8º, §2º); autorização genérica é nula (art. 8º, §4º) |
| II | Cumprimento de obrigação legal ou regulatória | nota fiscal, guarda de registros de acesso (Marco Civil, art. 15: 6 meses para provedores de aplicação), dados trabalhistas, KYC/PLD financeiro | indicar a norma específica |
| III | Administração pública (políticas públicas) | só para órgãos públicos | arts. 23 e ss. |
| IV | Estudos por órgão de pesquisa | instituições de pesquisa | anonimizar sempre que possível |
| V | Execução de contrato ou procedimentos preliminares, a pedido do titular | cadastro necessário para usar o SaaS, cobrança, entrega, suporte | só o necessário para o contrato; não cobre marketing nem treino de IA |
| VI | Exercício regular de direitos em processo judicial, administrativo ou arbitral | guarda de provas, logs para defesa | — |
| VII | Proteção da vida ou incolumidade física | emergências | — |
| VIII | Tutela da saúde (profissionais/serviços de saúde ou autoridade sanitária) | prontuário | só por profissionais/serviços de saúde |
| IX | Legítimo interesse do controlador ou de terceiro | segurança/antifraude, analytics de produto essencial, melhorias, comunicação com cliente sobre produtos similares | exige teste de balanceamento (LIA); **não vale** se prevalecerem direitos do titular; **não vale para dado sensível**; transparência reforçada; ANPD pode pedir RIPD (art. 10, §3º) |
| X | Proteção do crédito | birôs, análise de crédito | observar Lei do Cadastro Positivo e CDC |

Dados tornados manifestamente públicos pelo titular (art. 7º, §4º) dispensam consentimento, **mas** continuam sob os princípios, finalidade e direitos. Scraping de perfis públicos para treinar IA não é livre: exige finalidade compatível, base legal e transparência (art. 7º, §§3º, 4º e 7º).

## Dados pessoais sensíveis — art. 11

Só duas portas:

1. **Consentimento específico e destacado**, para finalidades específicas (art. 11, I) — checkbox separado, texto próprio, não embutido nos termos gerais.
2. **Sem consentimento**, apenas quando indispensável para (art. 11, II):
   a) obrigação legal/regulatória;
   b) políticas públicas (administração pública);
   c) estudos por órgão de pesquisa (anonimização sempre que possível);
   d) exercício regular de direitos, inclusive em contrato e processo;
   e) proteção da vida ou incolumidade física;
   f) tutela da saúde, por profissionais/serviços de saúde ou autoridade sanitária;
   g) **garantia da prevenção à fraude e à segurança do titular**, em processos de identificação e autenticação de cadastro em sistemas eletrônicos (base usada para biometria de login/KYC), resguardados os direitos do art. 9º e exceto se prevalecerem direitos do titular.

**Não existe legítimo interesse para dado sensível.** Não existe "execução de contrato" para dado sensível (a alínea "d" é exercício regular de direitos em contrato — interpretação restrita).

Regras adicionais:
- **Inferência gera dado sensível.** Se a IA deduz saúde, orientação sexual, religião ou opinião política a partir de dados comuns, o resultado é dado sensível (art. 11, §1º: aplica-se a qualquer tratamento que revele dado sensível e possa causar dano).
- Vedado compartilhar dados de saúde entre controladores com objetivo de vantagem econômica, salvo exceções do §4º do art. 11 (prestação de serviços de saúde, assistência farmacêutica, assistência à saúde, portabilidade a pedido do titular, transações financeiras e administrativas decorrentes).
- Operadoras de planos de saúde não podem usar dados para seleção de riscos na contratação ou exclusão de beneficiários (art. 11, §5º).

## Crianças e adolescentes — art. 14

- Sempre no **melhor interesse** da criança/adolescente.
- **Enunciado CD/ANPD nº 1/2023:** o tratamento pode usar as bases dos arts. 7º e 11 (não só consentimento parental), desde que observado o melhor interesse.
- Se a base for consentimento para **criança** (até 12 anos incompletos), ele deve ser **específico e em destaque**, dado por pelo menos um dos pais ou responsável legal (art. 14, §1º), e o controlador deve fazer esforços razoáveis para verificar que foi dado pelo responsável, consideradas as tecnologias disponíveis (§5º).
- Sem consentimento: só para contatar os pais/responsável, uma única vez, sem armazenar, ou para proteção — e nunca repassar a terceiro sem consentimento (§3º).
- Não condicionar participação em jogos/apps ao fornecimento de dados além do estritamente necessário (§4º).
- Informações em linguagem simples, clara, acessível, com recursos audiovisuais quando adequado (§6º).
- Somar com **ECA Digital (Lei 15.211/2025)** → ver `08-criancas-eca-digital.md`.

## Árvore de decisão rápida

```
O dado é sensível (ou a IA infere algo sensível)?
├─ Sim → É indispensável para obrigação legal, saúde, vida, direitos, ou antifraude em autenticação?
│        ├─ Sim → art. 11, II (registrar alínea) + RIPD
│        └─ Não → consentimento específico e destacado (art. 11, I) + RIPD; sem consentimento = NÃO trate
└─ Não → O titular é criança/adolescente?
         ├─ Sim → melhor interesse + art. 14 + ECA Digital; consentimento parental se base = consentimento
         └─ Não → É necessário para entregar o que o titular contratou/pediu?
                  ├─ Sim → execução de contrato (art. 7º, V)
                  └─ Não → Há lei que obriga? → obrigação legal (art. 7º, II)
                           └─ Não → O titular esperaria esse uso e o impacto é baixo? → legítimo interesse + LIA (art. 7º, IX; art. 10)
                                    └─ Não → consentimento (art. 7º, I)
```

## Implementação técnica de consentimento

Registro mínimo por consentimento (prova — art. 8º, §2º):

```sql
CREATE TABLE consent_records (
  id             UUID PRIMARY KEY,
  subject_id     UUID NOT NULL,            -- titular
  purpose        TEXT NOT NULL,            -- ex.: 'marketing_email', 'ai_training'
  granted        BOOLEAN NOT NULL,
  policy_version TEXT NOT NULL,            -- versão do texto exibido
  text_hash      TEXT NOT NULL,            -- hash do texto exato mostrado
  channel        TEXT NOT NULL,            -- 'web_signup', 'app_settings', 'cookie_banner'
  ip_hash        TEXT,                     -- opcional, pseudonimizado
  user_agent     TEXT,
  created_at     TIMESTAMPTZ NOT NULL DEFAULT now(),
  revoked_at     TIMESTAMPTZ
);
-- Append-only: revogação = novo registro ou preencher revoked_at; não apagar o histórico enquanto houver necessidade de prova.
```

Regras de UI:
- Checkbox **desmarcado** por padrão; um por finalidade.
- Recusar tão fácil quanto aceitar.
- Não condicionar o serviço a consentimento para finalidade não necessária (vício de consentimento — art. 8º, §3º).
- Mudança de finalidade incompatível com o consentimento original → informar **previamente** o titular, que pode revogar (art. 9º, §2º); mudança de informações do art. 9º (finalidade, forma, duração, controlador, compartilhamento) → informar com destaque (art. 8º, §6º). Boa prática: coletar novo consentimento explícito em vez de presumir.
- Se o tratamento é condição para fornecer o serviço, informe isso **com destaque** e os meios de exercer direitos (art. 9º, §3º).
- Revogação em um clique na área logada e efeito imediato nos sistemas downstream (fila/evento `consent.revoked`).
