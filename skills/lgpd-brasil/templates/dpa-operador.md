# Acordo de Tratamento de Dados Pessoais (DPA) — Controlador × Operador

<!--
INSTRUÇÕES PARA O AGENTE
- Minuta de cláusulas mínimas para anexar a contrato de prestação de serviços (SaaS B2B, provedores, freelancers).
- Base: arts. 37–42 e 46–48 da LGPD; Res. CD/ANPD 19/2024 (transferência internacional).
- Se houver transferência internacional, anexar as Cláusulas-Padrão Contratuais da ANPD INTEGRALMENTE e SEM ALTERAÇÕES (Anexo II).
- Minuta: revisão jurídica obrigatória antes de assinar.
-->

**Partes:** [CONTROLADOR], CNPJ [ ], ("Controlador") e [OPERADOR], CNPJ [ ], ("Operador").
**Contrato principal:** [identificação]. Este acordo prevalece sobre o contrato principal no que se refere a dados pessoais.

## Cláusula 1 — Objeto e instruções
1.1. O Operador tratará dados pessoais exclusivamente para prestar os serviços descritos no Anexo I e conforme instruções documentadas do Controlador (art. 39).
1.2. O Operador informará o Controlador se considerar que uma instrução viola a LGPD.
1.3. É vedado ao Operador usar os dados para finalidades próprias, **inclusive treinamento ou melhoria de modelos de inteligência artificial**, salvo autorização expressa e por escrito do Controlador.

## Cláusula 2 — Confidencialidade
2.1. Pessoas autorizadas a tratar os dados estão sujeitas a dever de confidencialidade.

## Cláusula 3 — Segurança
3.1. O Operador adotará medidas técnicas e administrativas aptas a proteger os dados (art. 46), no mínimo as do Anexo III.
3.2. O Operador manterá registro das operações de tratamento (art. 37).

## Cláusula 4 — Suboperadores
4.1. O Operador só contratará suboperadores com autorização [prévia específica / geral com aviso de [30] dias e direito de objeção] do Controlador.
4.2. O Operador imporá aos suboperadores obrigações equivalentes e responderá por eles.
4.3. Lista atual de suboperadores e países: Anexo I.

## Cláusula 5 — Transferência internacional
5.1. Transferências para fora do Brasil só ocorrerão com base em mecanismo do art. 33 da LGPD. Para os destinos listados no Anexo I, aplicam-se as Cláusulas-Padrão Contratuais aprovadas pela ANPD (Res. CD/ANPD 19/2024), constantes do Anexo II, que prevalecem em caso de conflito.

## Cláusula 6 — Direitos dos titulares
6.1. O Operador auxiliará o Controlador a atender pedidos dos titulares (arts. 18–20) em até [5] dias úteis da solicitação e encaminhará ao Controlador, em até [2] dias úteis, pedidos recebidos diretamente.

## Cláusula 7 — Incidentes
7.1. O Operador comunicará ao Controlador qualquer incidente de segurança envolvendo os dados em até **[24/48] horas** do conhecimento, com as informações do art. 48, §1º disponíveis, complementando-as assim que possível, para permitir ao Controlador cumprir o prazo de 3 dias úteis da Res. CD/ANPD 15/2024.
7.2. O Operador cooperará com a contenção, investigação e comunicação.

## Cláusula 8 — Auditoria e prestação de contas
8.1. O Operador disponibilizará as informações necessárias para demonstrar conformidade e permitirá auditorias razoáveis, com aviso prévio de [30] dias, ou aceitará relatórios independentes (ex.: ISO 27001, SOC 2) como alternativa.

## Cláusula 9 — Término
9.1. Ao término, o Operador eliminará ou devolverá os dados, a critério do Controlador, em até [30] dias, inclusive cópias e backups conforme ciclo de expiração documentado, salvo conservação exigida por lei (art. 16), e emitirá declaração de eliminação.

## Cláusula 10 — Responsabilidade
10.1. O Operador responde solidariamente pelos danos causados quando descumprir a LGPD ou as instruções lícitas do Controlador (art. 42, §1º, I).

---

## Anexo I — Descrição do tratamento

| Item | Descrição |
|---|---|
| Serviços | |
| Categorias de titulares | |
| Categorias de dados (indicar sensíveis) | |
| Finalidade | |
| Duração | |
| Retenção pelo Operador | |
| Suboperadores (nome, serviço, país) | |
| Uso de IA e provedores de modelo | |

## Anexo II — Cláusulas-Padrão Contratuais da ANPD

[Inserir o texto integral do modelo aprovado pela Res. CD/ANPD 19/2024, sem alterações, preenchendo apenas os campos indicados no próprio modelo.]

## Anexo III — Medidas de segurança mínimas

- Criptografia em trânsito (TLS 1.2+) e em repouso
- Controle de acesso por menor privilégio; MFA para acessos administrativos
- Registro de acessos a dados pessoais
- Gestão de vulnerabilidades e atualizações
- Backups criptografados e testados
- Ambientes de teste sem dados reais
- Treinamento da equipe
- Plano de resposta a incidentes
- [Para IA] retenção zero ou mínima de prompts; sem uso para treino; isolamento entre clientes
