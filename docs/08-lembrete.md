# Etapa 08 — Lembrete um dia antes

**Tempo:** 25 min (+ até 24 h de aprovação do modelo)

## Regra da janela de 24 horas

A Meta só permite mensagem livre se a cliente escreveu nas últimas 24 h. Lembrete de amanhã quase sempre cai fora dessa janela, então precisa de um **modelo (template) aprovado**.

## 1. Criar o modelo `lembrete_horario`

WhatsApp Manager → Message templates → Create

| Campo | Valor |
|---|---|
| Nome | `lembrete_horario` |
| Categoria | **Utility** |
| Idioma | Portuguese (BR) |
| Variáveis | `{{1}}` nome · `{{2}}` procedimento · `{{3}}` hora |

Exemplo de texto (escreva o seu):

```
Oi, {{1}}! Passando para lembrar do seu horário de {{2}} amanhã às {{3}}.
Se precisar remarcar, é só responder esta mensagem.
```

> ⚠️ Nada de promoção ou oferta. Se tiver, a Meta classifica como **Marketing** (cerca de 10× mais caro).

Aprovação: até 24 h. Crie logo e siga construindo.

## 2. Fluxo "Lembretes"

Novo fluxo, timezone `America/Sao_Paulo`.

### Schedule Trigger
- Todo dia às **10:00**

### Google Calendar — buscar eventos de amanhã
| Campo | Valor |
|---|---|
| Resource / Operation | Event / Get Many |
| Return All | ✅ |
| After | `{{ $today.plus({ days: 1 }) }}` |
| Before | `{{ $today.plus({ days: 2 }) }}` |

### Filter
- `{{ $json.description }}` **contains** `WhatsApp:`
- Isso descarta pausas, almoço e compromissos pessoais

### WhatsApp Business Cloud — Send Template
| Campo | Valor |
|---|---|
| Template | `lembrete_horario` |
| Recipient | `{{ $json.description.match(/WhatsApp: (\d+)/)[1] }}` |
| Body param 1 (nome) | `{{ $json.summary.split(' | ')[0] }}` |
| Body param 2 (procedimento) | `{{ $json.summary.split(' | ')[1] }}` |
| Body param 3 (hora) | `{{ DateTime.fromISO($json.start.dateTime).toFormat("HH'h'mm") }}` |

## 3. Respostas ao lembrete

Quando a cliente responde ("confirmado", "preciso remarcar"), a mensagem entra pelo **Fluxo 1** normalmente. O system prompt já orienta o agente a tratar confirmações e mandar remarcações para a recepção.

## Pronto quando

- [ ] Template aprovado
- [ ] Executando o fluxo manualmente com um evento de teste para amanhã, o lembrete chega com nome, procedimento e hora corretos
- [ ] Eventos sem `WhatsApp:` na descrição são ignorados
