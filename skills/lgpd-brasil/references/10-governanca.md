# 10 — Governança: encarregado, ROPA, RIPD, pequeno porte e programa de privacidade

## Encarregado (art. 41 e Res. CD/ANPD nº 18/2024)

- O **controlador** deve indicar encarregado. Operador: boa prática (a Res. 18/2024 trata a indicação pelo operador como facultativa/boa prática `[verificar]`).
- **Identidade e contato divulgados publicamente**, de forma clara e objetiva, preferencialmente no site (art. 41, §1º). Na Res. 18/2024: nome (pessoa natural ou jurídica) e canal de comunicação.
- Atividades (art. 41, §2º): aceitar reclamações e comunicações dos titulares, prestar esclarecimentos e adotar providências; receber comunicações da ANPD; orientar funcionários e contratados; executar demais atribuições do controlador ou de normas complementares.
- Pode ser funcionário ou externo (DPO as a service), pessoa natural ou jurídica.
- Evitar **conflito de interesse** (ex.: acumular com funções que decidem sobre o tratamento, como diretor de TI ou de marketing, sem salvaguardas).
- Deve ter recursos e autonomia técnica; não precisa de certificação específica.
- Ato formal de indicação (documento interno assinado).
- Comunicação em português.

**Agente de pequeno porte** (Res. CD/ANPD nº 2/2022): dispensado de indicar encarregado, **mas** deve disponibilizar canal de comunicação com o titular. Indicar é considerado boa prática.

## Agentes de tratamento de pequeno porte (Res. CD/ANPD nº 2/2022)

Quem é: microempresas, empresas de pequeno porte, startups (LC 182/2021), pessoas jurídicas sem fins lucrativos, pessoas naturais e entes despersonalizados que tratem dados — **exceto** se:
- realizarem **tratamento de alto risco** para os titulares; ou
- tiverem receita bruta acima dos limites da LC 123/2006 (ou de R$ 16 milhões / startups `[verificar]`); ou
- pertencerem a grupo econômico cuja receita global ultrapasse esses limites.

**Alto risco** = pelo menos um critério **geral** + um **específico**:
- Gerais: larga escala; ou possibilidade de afetar significativamente interesses e direitos fundamentais.
- Específicos: uso de tecnologias emergentes ou inovadoras (**IA entra aqui**); vigilância/controle de zonas acessíveis ao público; decisões unicamente automatizadas, inclusive perfilamento; dados sensíveis ou de crianças, adolescentes e idosos.

⚠ Uma startup pequena que usa IA para perfilamento ou com dados sensíveis em larga escala **perde** os benefícios.

Benefícios (quando aplicável): ROPA simplificado; encarregado dispensado (com canal); prazos em dobro em vários procedimentos (atendimento a titulares, comunicação de incidente salvo risco à integridade física/moral `[verificar]`); política simplificada de segurança.

## ROPA — Registro das operações de tratamento (art. 37)

Controlador e operador devem manter registro, especialmente quando baseado em legítimo interesse. Modelo: `templates/ropa.md`. A ANPD disponibiliza modelo de ROPA para pequenos agentes.

Campos mínimos recomendados por operação:
1. Nome do processo/funcionalidade (ex.: "Cadastro de usuários", "Chat com IA")
2. Área/responsável
3. Titulares (clientes, usuários finais, funcionários, leads, menores?)
4. Categorias de dados (comuns/sensíveis; lista de campos)
5. Finalidade específica
6. Base legal (art. 7º/11 + inciso) e, se LI, referência ao LIA
7. Fonte dos dados (titular, terceiro, público, inferido)
8. Sistemas e local de armazenamento (banco, bucket, vetor, logs)
9. Compartilhamento (operadores, terceiros) e país (transferência internacional + mecanismo)
10. Retenção e forma de eliminação
11. Medidas de segurança
12. Decisão automatizada? (art. 20)
13. Risco (baixo/médio/alto) e necessidade de RIPD

**Para software:** dá para gerar a base do ROPA a partir de schemas, migrations, models e integrações — a skill faz isso no Fluxo A, passo 3.

## RIPD — Relatório de Impacto à Proteção de Dados (arts. 5º, XVII; 10, §3º; 38)

A ANPD **pode exigir** (art. 38), especialmente para dados sensíveis e legítimo interesse. Recomendado **antes** de lançar:
- tratamento de alto risco (critérios acima);
- IA com dados pessoais em escala, perfilamento ou decisões automatizadas;
- biometria, saúde, geolocalização contínua, monitoramento;
- produtos para crianças/adolescentes;
- novas tecnologias ou combinações de bases.

Conteúdo mínimo (art. 38, parágrafo único): descrição dos tipos de dados coletados; metodologia de coleta e de garantia da segurança; análise do controlador quanto a medidas, salvaguardas e mecanismos de mitigação de risco. Modelo completo em `templates/ripd.md` (inclui seção para IA). Revisar ao mudar o tratamento e ao menos anualmente.

## LIA — Teste de legítimo interesse (art. 10; Guia ANPD fev/2024)

Três fases: **(1) finalidade legítima** (concreta, lícita, atual); **(2) necessidade** (dados mínimos, não há meio menos invasivo); **(3) balanceamento** (expectativa legítima do titular, impacto, salvaguardas: transparência, opt-out, minimização, segurança). Documentar em `templates/lia-legitimo-interesse.md`.

## Programa de privacidade (art. 50 — boas práticas e governança)

Roteiro em 8 fases (adaptado de cartilhas setoriais e do roteiro acadêmico de adequação):

| Fase | Entregas | Para um SaaS pequeno |
|---|---|---|
| 1. Sensibilização | apoio da liderança | 1 reunião |
| 2. Diagnóstico | responsável/comitê, encarregado, normas aplicáveis, contratos, sistemas | auditoria desta skill |
| 3. Avaliação | riscos e gaps, operadores, direitos não atendidos, plano de ação | relatório + backlog |
| 4. Mapeamento | ROPA, ciclo de vida, classificação de dados | ROPA gerado do código |
| 5. Políticas | política de privacidade, cookies, segurança, uso de IA, retenção, contratos/DPAs | templates |
| 6. Processos | atendimento a titulares, incidentes, privacy by design no SDLC, segurança técnica | DSR + plano de incidente + checklist de PR |
| 7. Treinamentos | onboarding, periódico, pentest | 1h/semestre + checklist |
| 8. Monitoramento | auditoria periódica, indicadores, revisão de documentos | rodar a skill a cada release relevante/trimestre |

### Medição de maturidade

Escala por pergunta: 1 inexistente · 2 fraco · 3 mediano · 4 bom · 5 excelente. Converta em % por domínio e classifique: **Baixo** 0–33,33% · **Moderado** 33,34–66,66% · **Alto** 66,67–100%. Reaplique periodicamente para ver evolução.

### Indicadores úteis

- % de operações no ROPA com base legal definida
- Tempo médio de resposta a pedidos de titulares (meta < 15 dias)
- Nº de incidentes e tempo até contenção/comunicação
- % de operadores com DPA + CPC
- % de colaboradores treinados no ano
- Nº de achados críticos abertos na última auditoria
