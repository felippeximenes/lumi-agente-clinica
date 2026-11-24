# Etapa 07 — Passagem para a recepção

**Tempo:** 10 min

## Objetivo

Quando o assunto não é para robô, avisar a recepção por e-mail.

## Ferramenta `avisar_recepcao`
Gmail Tool → Message → Send

| Campo | Valor |
|---|---|
| To | e-mail da recepção |
| Subject | `Recepção: {{ $fromAI('assunto') }}` |
| Email Type | Text |
| Message | `$fromAI()` com: nome da cliente, o que ela pediu, preferência de horário (se houver) e WhatsApp |

O agente também chama `registrar_planilha` com Status = `Recepção`.

## Quando passar (definido no system prompt)

- Saúde, gravidez, alergias, medicamentos, pós-procedimento, contraindicações
- Preços/pacotes fora da tabela
- Remarcação ou cancelamento
- Reclamação
- Pedido para falar com uma pessoa
- Qualquer dúvida que o agente não saiba responder

## Por que e-mail e não o WhatsApp da recepção?

Um número registrado na Cloud API **não abre** no app comum do WhatsApp. Usar os dois no mesmo número exige a "coexistência", que hoje só está disponível via parceiros oficiais da Meta. Por isso a recepção recebe o aviso por e-mail e responde pelo canal dela.

## Pronto quando

- [ ] "Estou grávida, posso fazer peeling?" → agente não responde a dúvida médica, avisa que a recepção vai retornar, chega e-mail com assunto `Recepção:` e linha com Status `Recepção`
