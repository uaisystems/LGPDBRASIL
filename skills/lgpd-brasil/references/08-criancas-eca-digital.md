# 08 — Crianças e adolescentes: LGPD art. 14 + ECA Digital (Lei 15.211/2025)

> Pontos marcados `[verificar]` dependem de regulamentação/fiscalização em andamento. Confirme no Planalto e em gov.br/anpd antes de afirmar ao usuário.

## Quem precisa olhar este arquivo

Qualquer produto **direcionado a** crianças/adolescentes **ou de acesso provável** por eles: redes sociais, jogos, apps educacionais, plataformas de vídeo, chatbots/IA de uso geral, marketplaces, lojas de apps, serviços de streaming. "Não é para menores" nos termos de uso **não basta** se o público real inclui menores.

- Criança: até 12 anos incompletos. Adolescente: 12 a 18 anos (ECA, Lei 8.069/1990).

## LGPD — art. 14 (resumo; detalhes em `02-bases-legais.md`)

- Melhor interesse sempre.
- Enunciado CD/ANPD 1/2023: bases dos arts. 7º e 11 aplicáveis, observado o melhor interesse.
- Consentimento para **criança** → específico, em destaque, por pai/mãe/responsável, com esforço razoável de verificação.
- Não condicionar jogos/apps a dados além do estritamente necessário.
- Linguagem adequada à idade.
- Incidente com dado de criança/adolescente = fator de risco relevante (Res. CD/ANPD 15/2024).

## ECA Digital — Lei nº 15.211, de 17/09/2025

Vigência informada: a partir de março de 2026 `[verificar]` data exata. Regulamentação e fiscalização atribuídas à ANPD (Decreto nº 12.880/2026 `[verificar]`), que publicou orientações preliminares e cronograma de fiscalização com foco inicial em aferição de idade `[verificar]`.

Obrigações principais para fornecedores de produtos/serviços de tecnologia com uso direcionado ou provável por menores (confirme a redação final no texto legal):

| Tema | Obrigação | O que verificar no sistema |
|---|---|---|
| Proteção por padrão | configurações mais protetivas como padrão para menores (privacidade, contato com estranhos, localização, recomendações) | defaults do perfil; quem pode enviar mensagem; perfil público? |
| Aferição de idade | mecanismos confiáveis de verificação de idade — **autodeclaração não basta** para conteúdos/serviços impróprios ou proibidos a menores | fluxo de cadastro; serviço de verificação; minimização dos dados usados para verificar |
| Supervisão parental | ferramentas para pais/responsáveis (limites, controles, relatórios) | painel parental; vinculação de contas |
| Contas de adolescentes em redes sociais | contas de menores de 16 anos vinculadas à conta de responsável legal `[verificar]` | modelo de contas; vínculo |
| Publicidade | vedado perfilamento para direcionar publicidade comercial a crianças e adolescentes; vedadas técnicas como análise emocional para esse fim | segmentação de anúncios; pixels; SDKs de ads em telas acessadas por menores |
| Jogos | vedação de **caixas de recompensa (loot boxes)** em jogos direcionados ou de acesso provável por menores | mecânicas de monetização |
| Conteúdo nocivo | mecanismos de denúncia, remoção e comunicação de conteúdos de exploração e abuso sexual às autoridades | canal de denúncia; SLA; fluxo de reporte |
| Lojas de apps e sistemas operacionais | aferição de idade e disponibilização de sinal de idade para apps, com consentimento parental para downloads conforme a lei `[verificar]` | integração com APIs de idade das lojas |
| Transparência | relatórios semestrais para plataformas acima do limite legal de usuários menores (1 milhão de usuários menores registrados `[verificar]`) | — |
| Sanções | advertência; multa de até 10% do faturamento no Brasil **ou** até R$ 50 milhões por infração; suspensão; proibição de atividades `[verificar]` valores | — |

## Implementação — boas práticas

1. **Avalie o acesso provável:** tipo de conteúdo, design, publicidade, dados de idade já coletados, pesquisas de público. Documente a conclusão (RIPD).
2. **Minimize a verificação de idade:** prefira provedores que devolvem só "maior/menor de X" sem guardar documento/selfie; descarte imagens após a verificação; nunca use biometria de verificação para outra finalidade (é dado sensível).
3. **Defaults protetivos** para contas identificadas como menores: perfil privado, sem DMs de desconhecidos, sem geolocalização, sem recomendações baseadas em perfilamento comercial, sem autoplay infinito quando possível.
4. **Sem pixels de publicidade** em áreas acessadas por menores; segmentação de anúncios desativada para contas de menores.
5. **IA e menores:** chatbots acessíveis a menores precisam de filtros de conteúdo adequados à idade, sem coleta de dados sensíveis, sem uso das conversas para treino sem base legal adequada e melhor interesse; transparência adaptada.
6. **Consentimento parental (quando a base for consentimento e o titular for criança):** fluxo com e-mail/conta do responsável e confirmação; registrar prova.
7. **RIPD obrigatório na prática** para qualquer produto com público infantojuvenil.

## Perguntas de auditoria

1. O produto é direcionado a menores ou tem acesso provável? Como isso foi avaliado?
2. Como a idade é aferida? Autodeclaração apenas?
3. Quais configurações padrão são aplicadas a contas de menores?
4. Há publicidade perfilada, pixels ou SDKs de ads alcançando menores?
5. Há loot boxes ou mecânicas pagas aleatórias?
6. Existe canal de denúncia e fluxo de remoção/comunicação?
7. Há supervisão parental?
8. Os textos são compreensíveis para a faixa etária?
