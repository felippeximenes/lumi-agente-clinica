# Etapa 04 — O cérebro: AI Agent

**Tempo:** 25 min

## Objetivo

Colocar o modelo para conversar com a cliente, com memória por número.

## Passo a passo

### 1. AI Agent
| Campo | Valor |
|---|---|
| Source for Prompt | Define below |
| Prompt (User Message) | `{{ $json.texto }}` |
| Options → System Message | cole o conteúdo de [`prompts/system-prompt.md`](../prompts/system-prompt.md) em modo **Expression** |

> Modo Expression é obrigatório para as variáveis `{{ $now }}` e do contato funcionarem dentro do prompt.

### 2. Chat Model — Anthropic
- Credencial: Anthropic API
- Modelo: **Claude Sonnet 5.5** (`claude-sonnet-5-5`)
- Alternativa mais barata: **Haiku 5.5**, se a clínica recebe muitas perguntas simples e repetidas

### 3. Memória — Simple Memory
| Campo | Valor |
|---|---|
| Session ID | Define below → `{{ $('WhatsApp Trigger').item.json.messages[0].from }}` |
| Context Window Length | `20` |

Cada número de cliente tem sua própria memória.

### 4. Resposta provisória
Para testar já nesta etapa, adicione depois do agente:

**WhatsApp Business Cloud** → Send → Text
- Sender Phone Number: seu Phone Number ID
- Recipient: `{{ $('WhatsApp Trigger').item.json.messages[0].from }}`
- Text Body: `{{ $json.output }}`

## Pronto quando

- [ ] O agente responde no WhatsApp se apresentando como a clínica
- [ ] Lembra o que você disse 2–3 mensagens antes
- [ ] Um segundo número de teste **não** vê a conversa do primeiro
