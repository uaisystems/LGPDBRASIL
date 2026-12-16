# 12 — Checklist de auditoria LGPD (software e IA)

Uso: avalie cada item como **OK**, **Parcial**, **Falha**, **N/A** ou **Não verificado**. Sempre registre a evidência (arquivo:linha, URL, documento, resposta do usuário). A severidade indicada é a **padrão** quando o item falha — ajuste pelo contexto (volume, dado sensível, menores, exposição pública).

## Critérios de severidade

| Nível | Quando usar | Exemplo |
|---|---|---|
| **CRÍTICO** | exposição ativa ou iminente de dados; dado sensível/de menor sem base legal; ausência total de segurança básica | tabela de usuários legível sem autenticação; chave secreta no frontend; bucket público com documentos |
| **ALTO** | violação clara da lei com risco relevante, ainda não explorada | sem forma de excluir conta; PII em logs de terceiros; LLM sem contrato; pixels antes do consentimento |
| **MÉDIO** | lacuna de conformidade com risco moderado | política desatualizada; ROPA incompleto; retenção indefinida de logs |
| **BAIXO** | melhoria de boa prática | textos pouco claros; falta de indicadores |
| **INFO** | observação sem não conformidade | recomendação de arquitetura |

## Pontuação

Por domínio: OK = 1; Parcial = 0,5; Falha = 0; N/A e Não verificado ficam fora do denominador (liste os não verificados no relatório).
`% domínio = soma / itens avaliados × 100` → **Baixo** 0–33,33 · **Moderado** 33,34–66,66 · **Alto** 66,67–100.
Qualquer item CRÍTICO em falha → o relatório deve destacar "não conforme" no resumo, independentemente da pontuação.

---

## GOV — Governança e responsabilização

| ID | Verificação | Evidência esperada | Norma | Sev. |
|---|---|---|---|---|
| GOV-01 | Controlador e operadores identificados (papéis definidos no B2B) | documento/contratos/termos | art. 5º, VI–VII; 37–40 | MÉDIO |
| GOV-02 | Encarregado indicado formalmente, com nome e contato públicos no site (ou canal, se pequeno porte) | página/política; ato de indicação | art. 41; Res. 18/2024; Res. 2/2022 | ALTO |
| GOV-03 | Enquadramento como agente de pequeno porte avaliado (inclui critério de alto risco) | memória de cálculo | Res. 2/2022 | BAIXO |
| GOV-04 | Programa/plano de adequação com responsáveis e prazos | backlog, plano | art. 50 | MÉDIO |
| GOV-05 | Treinamento de pessoas que acessam dados (inclui uso de IA por colaboradores) | registros | art. 50, §2º | MÉDIO |
| GOV-06 | Termos de confidencialidade para quem acessa dados | NDAs/cláusulas | art. 46–47 | MÉDIO |
| GOV-07 | Auditoria/revisão periódica definida | calendário, relatórios anteriores | art. 50 | BAIXO |

## MAP — Mapeamento, finalidade e base legal

| ID | Verificação | Evidência | Norma | Sev. |
|---|---|---|---|---|
| MAP-01 | ROPA existe e cobre as operações reais do sistema | `ROPA.md`/planilha vs. schema | art. 37 | ALTO |
| MAP-02 | Cada operação tem finalidade específica e base legal registrada | ROPA | arts. 6º, I; 7º | ALTO |
| MAP-03 | Dados sensíveis identificados e com base do art. 11 | schema; ROPA | art. 11 | CRÍTICO |
| MAP-04 | Minimização: campos coletados são necessários (sem CPF/data de nascimento/endereço "por via das dúvidas") | forms, schema, colunas nunca lidas | art. 6º, III | MÉDIO |
| MAP-05 | Uso real compatível com a finalidade informada (código vs. política) | integrações, eventos, envios | art. 6º, II | ALTO |
| MAP-06 | Legítimo interesse acompanhado de LIA documentado | LIA | art. 10 | MÉDIO |
| MAP-07 | RIPD para tratamentos de alto risco (sensíveis, IA, menores, larga escala, monitoramento) | RIPD | arts. 5º, XVII; 38 | ALTO |
| MAP-08 | Dados inferidos (perfis, scores, classificações de IA) mapeados | ROPA | arts. 5º, I; 12, §2º | MÉDIO |

## TRA — Transparência

| ID | Verificação | Evidência | Norma | Sev. |
|---|---|---|---|---|
| TRA-01 | Política de privacidade publicada, acessível de todas as páginas/app | URL | arts. 6º, VI; 9º | ALTO |
| TRA-02 | Política contém: finalidade, forma e duração, controlador, contato do encarregado, compartilhamentos, direitos, transferência internacional, uso de IA | texto | art. 9º; 41, §1º | MÉDIO |
| TRA-03 | Política fiel ao código (não promete o que não existe; não omite integrações) | comparação | art. 6º, VI; II | ALTO |
| TRA-04 | Aviso no ponto de coleta (forms) com link para a política | UI | art. 9º | BAIXO |
| TRA-05 | Linguagem clara; versão para crianças quando aplicável | texto | arts. 9º; 14, §6º | BAIXO |
| TRA-06 | Mudanças relevantes comunicadas aos titulares | changelog/e-mails | arts. 8º, §6º; 9º, §2º | MÉDIO |

## CON — Consentimento e cookies

| ID | Verificação | Evidência | Norma | Sev. |
|---|---|---|---|---|
| CON-01 | Consentimento (quando é a base) livre, informado, específico; checkbox não pré-marcado | UI | arts. 5º, XII; 8º | ALTO |
| CON-02 | Registro de prova do consentimento (quem, quando, versão do texto) | tabela/log | art. 8º, §2º | MÉDIO |
| CON-03 | Revogação fácil e gratuita, com efeito nos sistemas downstream | UI + código | arts. 8º, §5º; 18, IX | ALTO |
| CON-04 | Consentimento para dado sensível é destacado e específico | UI | art. 11, I | CRÍTICO |
| CON-05 | Nenhum cookie/pixel não essencial antes do consentimento | Network/código | Guia Cookies ANPD | ALTO |
| CON-06 | Banner com "Rejeitar" no mesmo nível de "Aceitar"; sem dark patterns | UI | Guia Cookies ANPD | MÉDIO |
| CON-07 | Link permanente para preferências de cookies | rodapé | Guia Cookies ANPD | BAIXO |
| CON-08 | Política/tabela de cookies coerente com o que é carregado | doc vs. código | art. 9º | BAIXO |
| CON-09 | Marketing (e-mail/SMS/WhatsApp) com opt-in e descadastro em um clique | código/templates | arts. 7º, I; 18, IX | MÉDIO |

## DIR — Direitos dos titulares

| ID | Verificação | Evidência | Norma | Sev. |
|---|---|---|---|---|
| DIR-01 | Canal para exercer direitos (área logada e/ou contato do encarregado) | UI/política | arts. 18; 41 | ALTO |
| DIR-02 | Acesso/confirmação: simplificado imediato; completo em até 15 dias | rota/processo | art. 19 | ALTO |
| DIR-03 | Correção de dados pelo titular | UI/rota | art. 18, III | MÉDIO |
| DIR-04 | Exclusão de conta efetiva (inclui storage, busca, vetores, chats, caches, analytics, operadores) | código | art. 18, IV e VI; 16 | ALTO |
| DIR-05 | Portabilidade/exportação em formato estruturado | rota | arts. 18, V; 19, §3º | MÉDIO |
| DIR-06 | Informação sobre compartilhamentos (lista de terceiros) | política/resposta | art. 18, VII | BAIXO |
| DIR-07 | Oposição a tratamentos sem consentimento (ex.: LI) | processo | art. 18, §2º | MÉDIO |
| DIR-08 | Propagação de correção/exclusão a terceiros com quem compartilhou | código/processo | art. 18, §6º | MÉDIO |
| DIR-09 | Registro de pedidos e prazos (prova de atendimento) | tabela/ticket | art. 6º, X | MÉDIO |
| DIR-10 | Verificação de identidade proporcional antes de atender | processo | art. 46 | MÉDIO |
| DIR-11 | Decisões automatizadas com canal de revisão e explicação de critérios | UI/processo/logs | art. 20 | ALTO |

## SEG — Segurança

| ID | Verificação | Evidência | Norma | Sev. |
|---|---|---|---|---|
| SEG-01 | Autenticação e autorização em todas as rotas que expõem dados pessoais | código/testes | art. 46 | CRÍTICO |
| SEG-02 | Sem IDOR: acesso limitado ao dono/tenant | código/testes | art. 46 | CRÍTICO |
| SEG-03 | BaaS com regras: RLS ativo (Supabase), regras Firebase restritivas | migrations/rules | art. 46 | CRÍTICO |
| SEG-04 | Sem dados pessoais desnecessários em logs/erros/URLs | código/logs | arts. 6º, III; 46 | ALTO |
| SEG-05 | Segredos fora do código e do frontend; rotação de segredos expostos | repo/bundle | art. 46 | CRÍTICO |
| SEG-06 | Senhas com Argon2id/bcrypt/scrypt | código | art. 46 | CRÍTICO |
| SEG-07 | TLS em trânsito; criptografia em repouso; campo a campo para sensíveis | config | arts. 46; 48, §3º | ALTO |
| SEG-08 | Storage privado; URLs assinadas | config | art. 46 | CRÍTICO |
| SEG-09 | MFA para admins/painéis; menor privilégio | config | art. 46 | ALTO |
| SEG-10 | Sem dados reais em ambientes de dev/teste; seeds sem PII real | seeds/fixtures | art. 46 | ALTO |
| SEG-11 | Dependências sem vulnerabilidades críticas conhecidas | audit | art. 46 | MÉDIO |
| SEG-12 | Rate limiting e proteção contra enumeração/força bruta | código | art. 46 | MÉDIO |
| SEG-13 | Cookies de sessão `HttpOnly`/`Secure`/`SameSite` | código | art. 46 | MÉDIO |
| SEG-14 | Log de acesso administrativo a dados pessoais | código | arts. 6º, X; 37 | MÉDIO |
| SEG-15 | Backups criptografados, testados, com retenção | config | art. 46 | MÉDIO |
| SEG-16 | Mascaramento de dados em telas internas/suporte | UI | arts. 6º, III; 46 | BAIXO |

## INC — Incidentes

| ID | Verificação | Evidência | Norma | Sev. |
|---|---|---|---|---|
| INC-01 | Plano de resposta a incidentes com papéis e contatos | documento | arts. 48; 50 | ALTO |
| INC-02 | Fluxo para comunicar ANPD e titulares em 3 dias úteis | plano/modelos | art. 48; Res. 15/2024 | ALTO |
| INC-03 | Registro de incidentes mantido por 5 anos | registro | Res. 15/2024 | MÉDIO |
| INC-04 | Monitoramento/alertas que permitam detectar incidentes | config | art. 46 | MÉDIO |
| INC-05 | Contratos obrigam operadores a avisar incidentes rapidamente | DPAs | arts. 39; 48 | MÉDIO |

## RET — Retenção e eliminação

| ID | Verificação | Evidência | Norma | Sev. |
|---|---|---|---|---|
| RET-01 | Prazos de retenção definidos por categoria | ROPA/política | arts. 15; 16 | MÉDIO |
| RET-02 | Rotinas automáticas de expurgo/anonimização | jobs/cron | art. 15 | MÉDIO |
| RET-03 | Soft delete seguido de expurgo real | código | art. 18, VI | ALTO |
| RET-04 | Exceções de guarda (fiscal, Marco Civil, processos) documentadas e dados bloqueados para outros usos | documento | art. 16 | MÉDIO |
| RET-05 | Anonimização real (não apenas pseudonimização) quando alegada | técnica | arts. 5º, III; 12 | MÉDIO |

## TER — Operadores, terceiros e transferência internacional

| ID | Verificação | Evidência | Norma | Sev. |
|---|---|---|---|---|
| TER-01 | Inventário de operadores/sub-operadores (nuvem, e-mail, pagamentos, analytics, IA, logs) com país | lista | arts. 37; 39 | MÉDIO |
| TER-02 | Contratos/DPAs com obrigações LGPD | contratos | arts. 39; 42 | ALTO |
| TER-03 | Mecanismo de transferência internacional (CPC da ANPD incorporadas) | contratos | art. 33; Res. 19/2024 | ALTO |
| TER-04 | Transferências informadas na política | texto | arts. 9º; 33 | MÉDIO |
| TER-05 | Compartilhamento com terceiros (não operadores) com base legal e informado | código/política | arts. 7º, §5º; 18, VII | ALTO |

## IA — Sistemas com inteligência artificial

| ID | Verificação | Evidência | Norma | Sev. |
|---|---|---|---|---|
| IA-01 | Provedores de LLM mapeados com contrato, retenção, região e sem uso para treino | termos/config | arts. 33; 39; 46 | ALTO |
| IA-02 | PII desnecessária removida/mascarada antes de enviar ao modelo | código | arts. 6º, III; 46 | MÉDIO |
| IA-03 | RAG/contexto filtrado por tenant/usuário no servidor; teste de isolamento | código/testes | art. 46 | CRÍTICO |
| IA-04 | Retenção de conversas/prompts definida e informada; usuário pode apagar | código/política | arts. 15; 18 | MÉDIO |
| IA-05 | Uso de dados de clientes para treino/fine-tuning com base legal, transparência e opt-out (sem dado sensível sem consentimento) | política/config | arts. 7º; 10; 11 | ALTO |
| IA-06 | Exclusão do titular propaga para embeddings, memórias, caches e datasets | código | art. 18, VI | ALTO |
| IA-07 | Interface informa que é IA, limitações, e orienta sobre dados sensíveis | UI | art. 6º, VI; CDC | MÉDIO |
| IA-08 | Decisões automatizadas com efeito relevante: revisão, explicação, log, teste de viés | processo | arts. 6º, IX; 20 | ALTO |
| IA-09 | Agentes: menor privilégio, confirmação humana para ações sensíveis, defesa contra prompt injection, allowlist de egress | código | art. 46 | ALTO |
| IA-10 | Ferramentas de observabilidade de LLM não recebem PII ou estão no ROPA com contrato | config | arts. 37; 46 | MÉDIO |
| IA-11 | Inferência de dados sensíveis identificada e tratada como sensível | design | art. 11, §1º | ALTO |
| IA-12 | RIPD/avaliação de impacto algorítmico para usos de alto risco | documento | art. 38; Res. 2/2022 | ALTO |
| IA-13 | Saídas sobre pessoas reais: mitigação de alucinação e canal de correção | design | art. 6º, V | BAIXO |

## MEN — Crianças e adolescentes

| ID | Verificação | Evidência | Norma | Sev. |
|---|---|---|---|---|
| MEN-01 | Avaliado se o serviço é direcionado ou de acesso provável por menores | documento | art. 14; Lei 15.211/2025 | ALTO |
| MEN-02 | Aferição de idade adequada ao risco (não só autodeclaração quando exigido) | fluxo | Lei 15.211/2025 | ALTO |
| MEN-03 | Consentimento parental específico e verificado quando a base for consentimento (criança) | fluxo | art. 14, §§1º, 5º | CRÍTICO |
| MEN-04 | Defaults protetivos para contas de menores | config | Lei 15.211/2025 | ALTO |
| MEN-05 | Sem publicidade perfilada/pixels de ads para menores | código | Lei 15.211/2025 | ALTO |
| MEN-06 | Sem loot boxes em jogos para menores | produto | Lei 15.211/2025 | ALTO |
| MEN-07 | Coleta mínima em jogos/apps (não condicionar ao excesso de dados) | forms | art. 14, §4º | MÉDIO |

## DEV — Ciclo de desenvolvimento (inclui código gerado por IA)

| ID | Verificação | Evidência | Norma | Sev. |
|---|---|---|---|---|
| DEV-01 | Checklist LGPD em PRs que tocam dados pessoais | template de PR/CI | art. 46, §2º | BAIXO |
| DEV-02 | Varredura de segredos e PII no CI (gitleaks/scanner desta skill) | CI | art. 46 | MÉDIO |
| DEV-03 | Código gerado por IA revisado contra falhas típicas (`13-padroes-codigo-ia.md`) | revisão | arts. 46; 49 | MÉDIO |
| DEV-04 | Agentes de código não têm acesso a dados reais de produção | config | art. 46 | ALTO |
| DEV-05 | Dados pessoais não são colados em ferramentas de IA externas por desenvolvedores sem política | política de uso de IA | arts. 33; 46 | MÉDIO |
