# Política Interna de Uso de Inteligência Artificial e Dados Pessoais — [EMPRESA]

Base: LGPD arts. 6º, 7º, 11, 20, 33, 46 e 50. Versão [X] · Data [AAAA-MM-DD] · Responsável: [encarregado/comitê]

## 1. Objetivo e alcance

Define como colaboradores e sistemas da [EMPRESA] usam ferramentas de IA (assistentes, agentes de código, APIs de modelos, recursos de IA no produto) sem violar a LGPD. Vale para funcionários, estagiários, terceirizados e fornecedores.

## 2. Ferramentas aprovadas

| Ferramenta | Uso permitido | Plano/contrato | Pode receber dados pessoais? |
|---|---|---|---|
| [ex.: assistente corporativo] | redação, análise | empresarial, sem treino | Sim, exceto sensíveis |
| [ex.: agente de código] | desenvolvimento | empresarial | **Não** (sem dados de produção) |
| [ex.: API de modelo no produto] | recurso X | DPA + CPC ANPD | conforme ROPA |

Ferramentas não aprovadas ou contas pessoais/gratuitas **não podem** receber dados pessoais, dados de clientes ou código confidencial.

## 3. Regras para colaboradores

1. Não inserir dados pessoais em IA, salvo em ferramenta aprovada e quando necessário para a tarefa.
2. **Nunca** inserir dados sensíveis (saúde, biometria, religião etc.), dados de crianças, documentos de identidade ou credenciais.
3. Prefira dados anonimizados ou fictícios em exemplos e testes.
4. Revise toda saída de IA antes de usar; a IA erra e pode inventar fatos sobre pessoas.
5. Não use IA para tomar sozinha decisões que afetem pessoas (contratação, crédito, desligamento, bloqueio de clientes) sem revisão humana.
6. Agentes de código não têm acesso a bancos de produção nem a segredos de produção.
7. Reporte imediatamente ao encarregado qualquer envio indevido de dados a uma IA (pode ser incidente).

## 4. Regras para IA no produto

1. Toda funcionalidade de IA com dados pessoais é registrada no ROPA antes do lançamento.
2. RIPD obrigatório para: dados sensíveis, menores, decisões automatizadas com efeito relevante, larga escala.
3. Provedor de modelo só com contrato que: proíbe uso para treino, define retenção (preferir zero), lista suboperadores e inclui CPC da ANPD para transferência internacional.
4. Minimização: remover/mascarar dados pessoais não necessários antes de enviar ao modelo.
5. Isolamento: contexto, RAG, memória e cache sempre filtrados por usuário/tenant no servidor, com teste automatizado.
6. Transparência: o usuário sabe que interage com IA, o que é enviado, por quanto tempo fica guardado e como apagar.
7. Treino com dados de clientes só com base legal definida, transparência e opt-out — nunca com dados sensíveis sem consentimento específico.
8. Decisões automatizadas: canal de revisão, explicação de critérios e logs (art. 20); testes de viés periódicos.
9. Agentes com ferramentas: menor privilégio, confirmação humana para ações externas/irreversíveis, proteção contra prompt injection.
10. Exclusão de dados do titular inclui conversas, embeddings, memórias, caches e datasets.

## 5. Governança

- Aprovação de novas ferramentas: [encarregado + segurança].
- Revisão desta política: anual ou quando houver mudança regulatória (ex.: aprovação do PL 2338/2023).
- Treinamento: no onboarding e anualmente.
- Descumprimento: medidas disciplinares conforme regulamento interno.

| Ciência do colaborador | Nome | Data | Assinatura |
|---|---|---|---|
