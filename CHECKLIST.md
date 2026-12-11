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
- [ ] 04 · AI Agent + OpenAI GPT + Simple Memory (20)
- [ ] 05 · ver_ocupados · conferir_horario · marcar_horario
- [ ] 06 · Planilha "Agendamentos" (6 colunas)
- [ ] 06 · registrar_planilha · enviar_localizacao · resposta final
- [ ] 07 · avisar_recepcao (Gmail)

## Fluxo 2 — Lembretes
- [ ] 08 · Template `lembrete_horario` (Utility) aprovado
- [ ] 08 · Schedule 10h → Calendar amanhã → Filter → Template

## Testes
- [ ] Áudio → 2 horários
- [ ] Confirmação → evento + linha + pino
- [ ] Conflito de horário
- [ ] Dúvida de saúde → recepção
- [ ] Remarcação → recepção
- [ ] Fora do escopo → recusa educada

## Produção
- [ ] Número definitivo registrado (PIN)
- [ ] Forma de pagamento no Billing Hub
- [ ] Sender Phone Number trocado nos 2 fluxos
- [ ] Limite de gasto na OpenAI

## Portfólio
- [ ] Workflows exportados e limpos
- [ ] GIF + prints em `assets/`
- [ ] README final
