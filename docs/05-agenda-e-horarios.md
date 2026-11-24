# Etapa 05 — Agenda e 2 horários

**Tempo:** 20 min

## Objetivo

Dar ao agente acesso à agenda da profissional para ver ocupação, conferir e marcar.

## Ferramentas (Google Calendar Tool, ligadas no conector **Tool** do AI Agent)

### `ver_ocupados`
| Campo | Valor |
|---|---|
| Resource | Calendar |
| Operation | Availability |
| Calendar | agenda da profissional |
| Start / End Time | `$fromAI()` (deixe o modelo preencher) |
| Output Format | **Booked Slots** |

### `conferir_horario`
| Campo | Valor |
|---|---|
| Resource | Calendar |
| Operation | Availability |
| Start / End Time | `$fromAI()` |
| Output Format | **Availability** |

### `marcar_horario`
| Campo | Valor |
|---|---|
| Resource | Event |
| Operation | Create |
| Start / End | `$fromAI()` |
| Summary | `$fromAI()` → formato `Nome | Procedimento` |
| Description | `WhatsApp: {{ $('WhatsApp Trigger').item.json.messages[0].from }}` |
| Show Me As | **Busy** |

> O formato `Nome | Procedimento` no título e `WhatsApp: número` na descrição são usados pelo fluxo de lembretes (Etapa 08). Não mude.

### Tool Description
Em cada ferramenta: **Tool Description → Set Manually** e cole o texto de [`prompts/tool-descriptions.md`](../prompts/tool-descriptions.md).

## Intervalo entre clientes

Some o tempo de preparo/limpeza à duração no prompt. Ex.: limpeza de pele de 60 min + 15 min de preparo = **75 min** no evento.

## Pronto quando

- [ ] "Quero limpeza de pele amanhã à tarde" → agente oferece **exatamente 2** horários livres
- [ ] Os horários batem com a agenda real (nenhum cai sobre evento existente)
