# 09 — Transferência internacional (arts. 33 a 36 e Res. CD/ANPD nº 19/2024)

## Quando há transferência internacional

Sempre que dados pessoais vão para **país estrangeiro ou organismo internacional** do qual o Brasil não seja membro — inclusive:
- nuvem com região fora do Brasil (AWS us-east-1, Vercel, Supabase em região dos EUA, Firebase multi-região);
- **provedores de LLM** (OpenAI, Anthropic, Google, etc.) processando nos EUA/UE;
- ferramentas SaaS (e-mail, CRM, analytics, suporte, logs, observabilidade) hospedadas no exterior;
- acesso remoto a dados por equipe no exterior.

Coleta direta pelo controlador estrangeiro junto ao titular no Brasil não é "transferência" (é coleta — mas a LGPD se aplica pelo art. 3º). `[verificar]` nuances na Res. 19/2024.

## Hipóteses permitidas (art. 33)

| Inciso | Mecanismo | Uso prático |
|---|---|---|
| I | País/organismo com grau de proteção adequado reconhecido pela ANPD | consultar decisões de adequação da ANPD `[verificar]` lista vigente |
| II, a | **Cláusulas contratuais específicas** para determinada transferência | casos sob medida, aprovação da ANPD |
| II, b | **Cláusulas-padrão contratuais (CPC)** | **mecanismo mais usado por SaaS** |
| II, c | Normas corporativas globais | grupos multinacionais, aprovação da ANPD |
| II, d | Selos, certificados e códigos de conduta | quando regulamentados |
| III | Cooperação jurídica internacional | autoridades |
| IV | Proteção da vida | emergências |
| V | Autorização da ANPD | — |
| VI | Compromisso em acordo de cooperação internacional | — |
| VII | Execução de política pública | poder público |
| VIII | **Consentimento específico e em destaque** do titular, com informação prévia sobre o caráter internacional | pouco robusto como base principal (revogável) |
| IX | Hipóteses do art. 7º, II, V e VI (obrigação legal, **execução de contrato a pedido do titular**, exercício de direitos) | ex.: reserva de hotel no exterior pedida pelo titular |

## Res. CD/ANPD nº 19/2024 (Regulamento de Transferência Internacional)

- Aprova o **modelo de cláusulas-padrão contratuais (CPC)** da ANPD.
- As CPC devem ser incorporadas **integralmente e sem alterações** no contrato (podem estar em anexo); cláusulas adicionais não podem contrariá-las.
- Prazo de adequação: contratos com transferências baseadas em instrumentos anteriores tiveram **12 meses** (até **agosto de 2025**) para incorporar as CPC. Em dez/2026 **já deve estar feito**.
- CPC de outras jurisdições (ex.: SCCs europeias) podem ser reconhecidas como equivalentes pela ANPD mediante procedimento próprio `[verificar]` decisões de equivalência publicadas.
- Transparência: o controlador deve publicar em seu site, em linguagem simples, informações sobre as transferências (página específica ou seção da política) `[verificar]` exigência exata no texto.

## Checklist prático para SaaS/IA

- [ ] Listar todos os operadores e sub-operadores com **país** de processamento (ROPA → coluna "transferência internacional").
- [ ] Para cada um: mecanismo do art. 33 escolhido (normalmente CPC da ANPD).
- [ ] Contratos/DPAs com CPC da ANPD incorporadas — muitos provedores globais já oferecem adendo para Brasil/LGPD; verificar se usa o **modelo da ANPD** (Res. 19/2024) e não só SCCs da UE.
- [ ] Política de privacidade informa transferências, países e mecanismo.
- [ ] Considerar região Brasil (ex.: AWS sa-east-1, Azure Brazil South, GCP southamerica-east1) para dados sensíveis/volume alto — reduz risco, mas não elimina transferência se houver suporte/IA no exterior.
- [ ] Provedores de LLM: confirmar região de inferência, retenção e se há opção de residência de dados.

## Como redigir na política de privacidade (exemplo)

> Alguns de nossos fornecedores processam dados fora do Brasil, principalmente nos Estados Unidos: hospedagem ([PROVEDOR]), envio de e-mails ([PROVEDOR]) e processamento de inteligência artificial ([PROVEDOR]). Essas transferências são feitas com base em cláusulas-padrão contratuais aprovadas pela ANPD (art. 33, II, "b", da LGPD) e com medidas de segurança equivalentes às adotadas no Brasil.
