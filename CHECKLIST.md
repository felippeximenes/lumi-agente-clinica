# Checklist geral — Lumi

## Preparação
- [x] Repositório criado e no GitHub
- [ ] `.env` local fora do Git
- [x] Portfólio Meta "Lumi" (2FA ativo, e-mail confirmado)
- [ ] App de desenvolvedor Meta — bloqueado ("Nenhuma empresa disponível"), chamado ao suporte
- [ ] Chip novo para o número do WhatsApp
- [x] OpenAI: projeto "Lumi", limite rígido US$ 10/mês, chave `lumi-n8n`
- [x] n8n Cloud: instância `felippeximenes.app.n8n.cloud`, timezone São Paulo
- [x] Planilha "Agendamentos" (6 colunas) no Google Drive

## Fluxo 1 — Agente da clínica
- [ ] 01 · App Meta + System User + token permanente
- [ ] 01 · Credenciais WhatsApp OAuth API e WhatsApp API
- [ ] 02 · Trigger sem status updates
- [ ] 02 · Switch texto/áudio
- [ ] 02 · Webhook inscrito (`subscribed_apps` → success)
- [ ] 03 · Download de mídia + transcrição `gpt-transcribe`
- [x] 04 · AI Agent + OpenAI GPT + Simple Memory (20) — testado via Chat Trigger
- [x] 05 · ver_ocupados · conferir_horario · marcar_horario
- [x] 06 · Planilha "Agendamentos" (6 colunas)
- [ ] 06 · registrar_planilha · enviar_localizacao · resposta final
- [x] 07 · avisar_recepcao (Gmail)

## Fluxo 2 — Lembretes
- [ ] 08 · Template `lembrete_horario` (Utility) aprovado
- [x] 08 · Schedule 10h → Calendar amanhã → Filter → Dados (testado)
- [ ] 08 · Nó WhatsApp Send Template (depende da Meta)

## Canal Telegram (alternativa)
- [x] Bot @lumi_agendamento_bot + credencial no n8n
- [x] Fluxo "Lumi – Telegram" publicado
- [x] Texto, memória e recepção
- [x] Áudio (com ajuste .oga → .ogg)
- [x] Agendamento completo + pino de localização
- [x] Resposta de erro amigável quando um passo falhar
- [x] Reserva segura: sub-fluxo grava → confere → desfaz se houver conflito
- [x] Lembretes pelo Telegram (todo dia às 10h)

## Testes
- [ ] Áudio → 2 horários
- [x] Confirmação → evento + linha (pino depende do WhatsApp)
- [x] Conflito de horário
- [x] Dúvida de saúde → recepção
- [x] Remarcação → recepção
- [x] Fora do escopo → recusa educada

## Produção
- [ ] Número definitivo registrado (PIN)
- [ ] Forma de pagamento no Billing Hub
- [ ] Sender Phone Number trocado nos 2 fluxos
- [ ] Limite de gasto na OpenAI

## Portfólio
- [ ] Workflows exportados e limpos
- [x] GIF da conversa no Telegram em `assets/`
- [ ] README final
