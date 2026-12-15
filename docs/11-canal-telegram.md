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

## Robustez (15/12/2026)

### Resposta amigável em caso de erro
`Baixar áudio`, `Ajustar formato`, `Transcrever` e `Lumi` usam **On Error → Continue (using error output)**.
Se qualquer um falhar, o nó **Responder erro** envia: *"Desculpe, tive um probleminha para entender sua mensagem agora. Pode me escrever de novo?"* — a cliente nunca fica sem resposta.

### Reserva segura (sem horário duplicado)
Sugestão recebida no LinkedIn: conferir e gravar são dois passos separados; duas clientes podem conferir o mesmo horário no mesmo segundo.
Solução: a ferramenta `marcar_horario` virou **`reservar_horario`**, que chama o sub-fluxo **Lumi – Reservar horário** (`workflows/reservar-horario.md`):

```
Pedido de reserva ─► Criar evento ─► Eventos no horário ─► Checar conflito ─► Teve conflito?
                                                                              ├─ sim ─► Desfazer reserva ─► reservado=false
                                                                              └─ não ─► reservado=true
```

**Grava primeiro, confere depois.** Se outro evento ocupa o horário, a própria reserva é desfeita e a Lumi pede desculpas e oferece 2 novos horários.
No pior caso (duas reservas no mesmo milissegundo) as duas se desfazem — nunca ficam duas clientes no mesmo horário.
Teste: 1ª reserva → `reservado=true`; 2ª no mesmo horário → conflito detectado, evento removido, `reservado=false`.

### Lembretes pelo Telegram
O fluxo **Lumi – Lembretes** (todo dia às 10h) agora envia a mensagem pelo bot. No Telegram não há janela de 24h nem template.
Teste manual: lembrete da drenagem de 16/12 às 15h entregue no Telegram.

### Ajustes de prompt após a gravação (v1.5)
- Se a cliente já escolheu o horário e deu o nome completo, **reserva direto** (sem pedir confirmação de novo).
- Dúvida de saúde junto com agendamento: **reserva e avisa a recepção** (não deixa "pendente").
- **Sem markdown**: o Telegram exibia os `**` literalmente.

Demo final: `assets/demo-telegram.gif` — áudio, 2 horários (desviando das 9h já ocupadas), reserva 10h15 + pino, isotretinoína → recepção, horário mantido.
