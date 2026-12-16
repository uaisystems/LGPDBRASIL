# Relatório de Impacto à Proteção de Dados Pessoais (RIPD) — [TRATAMENTO]

Base: arts. 5º, XVII; 10, §3º; 38 da LGPD. Versão [X] · Data [AAAA-MM-DD] · Próxima revisão: [data, no máximo 12 meses]

## 1. Identificação dos agentes

| Papel | Nome | Contato |
|---|---|---|
| Controlador | | |
| Operador(es) | | |
| Encarregado | | |
| Responsável pela elaboração | | |

## 2. Necessidade do RIPD

Motivo: [ ] dado sensível · [ ] crianças/adolescentes/idosos · [ ] larga escala · [ ] IA/tecnologia emergente · [ ] decisão automatizada/perfilamento · [ ] vigilância/monitoramento · [ ] legítimo interesse · [ ] solicitado pela ANPD · [ ] outro: ___

## 3. Descrição do tratamento

- **Natureza:** como os dados são coletados, armazenados, usados, compartilhados e eliminados (fluxo; anexar diagrama).
- **Escopo:** tipos de dados (listar; marcar sensíveis), volume de titulares, frequência, abrangência geográfica, retenção.
- **Contexto:** relação com os titulares, expectativas, vulnerabilidade (menores, pacientes, empregados), tecnologias novas.
- **Finalidade:** o que se pretende alcançar, benefícios para o controlador e para os titulares.

## 4. Partes interessadas consultadas

[encarregado, segurança, jurídico, produto, representantes de usuários, operadores]

## 5. Necessidade e proporcionalidade

| Pergunta | Resposta |
|---|---|
| Base legal (art. 7º/11/14) e justificativa | |
| Os dados são o mínimo necessário? O que foi descartado? | |
| Há alternativa menos invasiva? | |
| Como a qualidade/exatidão é garantida? | |
| Como os titulares são informados? | |
| Como exercem direitos (acesso, exclusão, revisão)? | |
| Operadores e garantias contratuais | |
| Transferência internacional e mecanismo | |
| Retenção e eliminação | |

## 6. Identificação e avaliação de riscos

Probabilidade (P) e impacto (I) de 1 a 3; nível = P × I (1–2 baixo, 3–4 médio, 6–9 alto).

| # | Risco ao titular | P | I | Nível |
|---|---|---|---|---|
| R1 | Acesso não autorizado / vazamento | | | |
| R2 | Uso para finalidade incompatível | | | |
| R3 | Reidentificação de dados pseudonimizados | | | |
| R4 | Discriminação por decisão automatizada | | | |
| R5 | Retenção excessiva | | | |
| R6 | Impossibilidade de exercer direitos | | | |
| R7 | Transferência para país sem proteção adequada | | | |
| R8 | [específico do caso] | | | |

## 7. Medidas para tratar os riscos

| Risco | Medida (técnica/administrativa) | Efeito (reduz P/I) | Risco residual | Responsável | Prazo |
|---|---|---|---|---|---|
| R1 | criptografia de campo, RBAC, MFA, logs de acesso | | | | |

## 8. Seção específica para IA (preencher se aplicável)

| Item | Resposta |
|---|---|
| Modelo(s) e provedor(es); versão | |
| Dados de entrada (prompt, contexto, RAG) | |
| Dados usados para treino/ajuste e base legal | |
| Retenção no provedor; uso para treino pelo provedor | |
| Isolamento entre usuários/tenants (RAG, memória, cache) | |
| Decisões automatizadas e mecanismo de revisão (art. 20) | |
| Explicabilidade: quais critérios podem ser informados | |
| Testes de viés/discriminação (métricas, grupos, resultado) | |
| Testes de segurança (prompt injection, extração de dados) | |
| Supervisão humana | |
| Transparência ao usuário (aviso de IA, limitações) | |
| Plano de contingência (desligar recurso, fallback) | |

## 9. Conclusão e aprovação

Risco residual: [aceitável / aceitável com condições / inaceitável → não implementar ou consultar a ANPD].

| Nome | Função | Data | Assinatura |
|---|---|---|---|
| | Encarregado | | |
| | Representante do controlador | | |
| | Representante do operador (se houver) | | |
| | Responsável pela elaboração | | |

## 10. Histórico de revisões

| Versão | Data | Mudança | Autor |
|---|---|---|---|
