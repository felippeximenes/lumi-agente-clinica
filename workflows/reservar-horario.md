# Sub-fluxo: Lumi – Reservar horário

Chamado pela ferramenta `reservar_horario` (nó *Call n8n Workflow Tool*).

**Entradas:** `inicio`, `fim` (ISO 8601, -03:00), `titulo` ("Nome | Procedimento"), `contato`.

| # | Nó | O que faz |
|---|---|---|
| 1 | Pedido de reserva | Execute Workflow Trigger com as 4 entradas |
| 2 | Criar evento | Google Calendar → Create (Busy, descrição `WhatsApp: <contato>`) |
| 3 | Eventos no horário | Google Calendar → Get Many no intervalo `inicio`–`fim` (Always Output Data) |
| 4 | Checar conflito | Code: outros eventos ativos e "busy" além do recém-criado? |
| 5 | Teve conflito? | IF |
| 6a | Desfazer reserva | Google Calendar → Delete no evento criado → `reservado=false` |
| 6b | Resultado: reservado | `reservado=true`, `eventoId` |

```js
// Checar conflito
const meu = $('Criar evento').first().json;
const outros = $input.all().map(i => i.json)
  .filter(e => e.id && e.id !== meu.id && e.status !== 'cancelled' && e.transparency !== 'transparent');
return [{ json: { eventoId: meu.id, conflito: outros.length > 0, ocupadoPor: outros.map(e => e.summary) } }];
```
