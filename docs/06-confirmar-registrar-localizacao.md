# Etapa 06 — Confirmar, registrar e enviar localização

**Tempo:** 20 min

## Objetivo

Depois de marcar, registrar na planilha, mandar o pino da clínica e responder a cliente.

## 1. Planilha "Agendamentos" (Google Sheets)

Crie a planilha com estas 6 colunas na linha 1:

| Nome | WhatsApp | Procedimento | Horário | Status | Registrado em |
|---|---|---|---|---|---|

- **Horário**: `dd/mm/aaaa hh:mm`
- **Status**: `Confirmado` ou `Recepção`

## 2. Ferramenta `registrar_planilha`
Google Sheets Tool → **Append Row** → Mapping: **Map Each Column Manually**

| Coluna | Valor |
|---|---|
| Nome | `$fromAI()` |
| WhatsApp | `{{ $('WhatsApp Trigger').item.json.messages[0].from }}` |
| Procedimento | `$fromAI()` |
| Horário | `$fromAI()` |
| Status | `$fromAI()` |
| Registrado em | `{{ $now.toFormat('dd/LL/yyyy HH:mm') }}` |

## 3. Ferramenta `enviar_localizacao`
WhatsApp Business Cloud Tool → Send

| Campo | Valor |
|---|---|
| Message Type | **Location** |
| Recipient | número da cliente |
| Latitude / Longitude | fixas (do `.env`) |
| Name | nome da clínica |
| Address | endereço completo |

> Coordenadas: no Google Maps, clique com o **botão direito** no local → o primeiro item do menu são lat/long; clique para copiar.

## 4. Nó final de resposta
WhatsApp Business Cloud → Send → Text
- Text Body: `{{ $json.output }}`

(É o mesmo nó de teste da Etapa 04, agora definitivo.)

## Pronto quando

- [ ] Confirmar um horário gera: **evento** no Calendar + **linha** na planilha + **pino** no WhatsApp + mensagem de confirmação
