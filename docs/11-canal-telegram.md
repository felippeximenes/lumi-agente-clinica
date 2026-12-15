# Etapa 11 — Canal Telegram (alternativa gratuita ao WhatsApp)

Enquanto o app da Meta está bloqueado, a Lumi atende pelo **Telegram**: grátis, sem chip e sem aprovação.
O cérebro (agente, memória e ferramentas) é o mesmo do fluxo de teste — só muda a porta de entrada e saída.

Bot: **@lumi_agendamento_bot** · Fluxo n8n: **Lumi – Telegram**

## Arquitetura

```
Telegram Trigger ─► É áudio? ─┬─ sim ─► Baixar áudio ─► Ajustar formato ─► Transcrever ─┐
                              └─ não ──────────────────────────────────────────────────┤
                                                                                       ▼
                                                     Entrada ─► Lumi (GPT + memória) ─► Responder
                                                                 ├─ ver_ocupados / conferir_horario / marcar_horario
                                                                 ├─ registrar_planilha · avisar_recepcao
                                                                 └─ enviar_localizacao (Telegram sendLocation)
```

## Passo a passo

1. **Criar o bot** no @BotFather: `/newbot` → nome → usuário terminado em `bot`.
2. Guardar o **token** no `.env` (`TELEGRAM_BOT_TOKEN=`) — nunca no GitHub.
3. No n8n, credencial **Telegram API** com o token. Ela é aplicada nos 4 nós do Telegram.
4. **Publicar** o fluxo (o n8n registra o webhook no Telegram).

## Detalhes importantes

| Ponto | Solução |
|---|---|
| Áudio do Telegram vem como `.oga` e a OpenAI recusa (`Unsupported file format oga`) | Nó **Ajustar formato** (Code) renomeia para `audio.ogg` / `audio/ogg` antes de transcrever |
| Campo `whatsapp` nas ferramentas | Guarda o **ID do chat** do Telegram; mantido com o mesmo nome para reaproveitar as ferramentas |
| Contato no e-mail da recepção | Linha fixa `Contato: Telegram <id>` no final da mensagem |
| Memória por cliente | Session ID = `tg-<chat.id>` |

## Testes (14–15/12/2026)

| Teste | Resultado |
|---|---|
| Saudação | ✅ Apresentou-se como assistente da clínica |
| Pedido fora da tabela (histórico de preços) | ✅ E-mail para recepção + linha *Recepção* |
| Continuação ("Limpeza de pele") | ✅ Usou a memória da conversa |
| **Áudio** "quero drenagem na quarta à tarde" | ✅ Transcreveu e ofereceu 13h ou 15h |
| Agendamento completo + pino de localização | ✅ "15h, Felippe Ximenes" → conferiu, marcou 15h–16h05, registrou *Confirmado* e enviou o pino |

## Voltando para o WhatsApp depois

Trocar `Telegram Trigger` → `WhatsApp Trigger`, `Baixar áudio` → download de mídia do WhatsApp,
`Responder` e `enviar_localizacao` → nós do WhatsApp Business Cloud, e "Telegram" → "WhatsApp" no prompt.
