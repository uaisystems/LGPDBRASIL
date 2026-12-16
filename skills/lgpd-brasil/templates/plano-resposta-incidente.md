# Plano de Resposta a Incidentes com Dados Pessoais — [EMPRESA]

Base: arts. 46–48 e 50 da LGPD; Res. CD/ANPD 15/2024. Versão [X] · Aprovado em [data] · Teste (simulado) a cada [6/12] meses.

## 1. Papéis e contatos

| Papel | Nome | Contato principal | Contato reserva |
|---|---|---|---|
| Coordenador do incidente | | | |
| Encarregado (DPO) | | | |
| Responsável técnico / segurança | | | |
| Jurídico | | | |
| Comunicação | | | |
| Direção | | | |
| Fornecedores críticos (nuvem, LLM, e-mail) | | suporte/abuse | |

## 2. O que é incidente

Qualquer evento confirmado relacionado à violação da confidencialidade, integridade, disponibilidade ou autenticidade de dados pessoais: vazamento, acesso indevido, exclusão acidental, ransomware, envio a destinatário errado, chave/credencial exposta, bucket público, erro de configuração, falha de isolamento entre clientes, exfiltração via IA.

## 3. Fluxo

| Etapa | Prazo-alvo | Ações | Registro |
|---|---|---|---|
| 1. Detecção e reporte interno | imediato | qualquer pessoa reporta em [canal]; registrar **data/hora do conhecimento** | ticket |
| 2. Contenção | horas | revogar credenciais, isolar sistemas, fechar acesso, preservar evidências | ações |
| 3. Avaliação | até 24–48h | dados afetados, titulares, categorias (sensível, menores, financeiro, autenticação, sigilo, larga escala), exposição vs. acesso confirmado | avaliação de risco |
| 4. Decisão de comunicar | até 48h | risco ou dano relevante? (critérios da Res. 15/2024) — registrar justificativa | decisão |
| 5. Comunicação ANPD | **até 3 dias úteis** do conhecimento (pequeno porte: em dobro) | formulário no site da ANPD; complementar em até 20 dias úteis | protocolo |
| 6. Comunicação titulares | **até 3 dias úteis** | individual quando possível; linguagem simples | cópias |
| 7. Mitigação | contínuo | reset de senhas, invalidação de sessões, alertas de phishing, apoio aos titulares | ações |
| 8. Pós-incidente | até 30 dias | causa raiz, correções, atualizar RIPD/plano, treinamento | relatório |

## 4. Avaliação de risco (preencher)

| Pergunta | Resposta |
|---|---|
| Quando o incidente ocorreu / foi conhecido? | |
| Tipo (confidencialidade/integridade/disponibilidade) | |
| Dados afetados (listar categorias) | |
| Dados sensíveis? Menores/idosos? Financeiros? Autenticação? Sigilo? | |
| Nº aproximado de titulares | |
| Dados estavam criptografados (chave segura)? (art. 48, §3º) | |
| Há evidência de acesso/uso indevido? | |
| Consequências prováveis para os titulares | |
| **Conclusão:** risco ou dano relevante? | [Sim → comunicar] [Não → registrar justificativa] |

## 5. Modelo — comunicação à ANPD (conteúdo do art. 48, §1º)

1. Identificação do controlador e do encarregado.
2. Descrição da natureza e da categoria dos dados afetados.
3. Número de titulares afetados (e se há crianças, adolescentes ou idosos).
4. Medidas técnicas e de segurança utilizadas antes do incidente.
5. Riscos relacionados ao incidente e possíveis impactos.
6. Motivos da demora, se a comunicação não foi imediata.
7. Medidas adotadas e a adotar para reverter ou mitigar os efeitos.
8. Data do incidente e data do conhecimento.
9. Comunicação aos titulares: se feita, quando e como.

## 6. Modelo — comunicação ao titular

> **Assunto:** Aviso importante sobre seus dados no [PRODUTO]
>
> Olá, [nome].
>
> **O que aconteceu:** em [data], identificamos [descrição simples].
> **Quais dados seus foram envolvidos:** [lista].
> **Quais riscos isso pode trazer:** [ex.: tentativas de golpe por e-mail].
> **O que já fizemos:** [ações].
> **O que recomendamos que você faça agora:** [1. troque sua senha; 2. desconfie de mensagens pedindo dados; …].
> **Dúvidas:** fale com nosso encarregado, [nome], em [contato].
>
> Pedimos desculpas pelo ocorrido. [Assinatura]

## 7. Registro de incidentes (manter por no mínimo 5 anos)

| ID | Data conhecimento | Descrição | Dados/titulares | Risco relevante? | Comunicado ANPD (data/protocolo) | Comunicado titulares | Medidas | Encerrado em |
|---|---|---|---|---|---|---|---|---|
