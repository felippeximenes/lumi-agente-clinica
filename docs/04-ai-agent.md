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

### 2. Chat Model — OpenAI
- Nó: **OpenAI Chat Model**
- Credencial: **OpenAI** (a mesma chave usada na transcrição da Etapa 03)
- Modelo: o mais recente da linha **Sol** disponível na lista do nó — bom equilíbrio entre qualidade e custo para seguir regras e usar ferramentas
- Alternativa mais barata: linha **Luna**, se a clínica recebe muitas perguntas simples e repetidas
- **Use Responses API: ligado** (padrão no nó novo)

> ⚠️ Lições do primeiro teste:
> - Modelos com raciocínio (linha Sol) **não aceitam ferramentas pela API antiga** (`/chat/completions`). Use o nó *OpenAI Chat Model* atual com **Use Responses API** ligado.
> - O nó **AI Agent** precisa estar na versão mais recente (3.x). A 1.7 recusa esses modelos. Se importar um fluxo antigo: botão direito no nó → *Replace* → *AI Agent*.

> Vantagem: uma única conta e uma única chave (OpenAI) para o agente **e** para os áudios.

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
