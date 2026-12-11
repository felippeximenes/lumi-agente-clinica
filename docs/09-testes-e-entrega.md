# Etapa 09 — Testes e entrega

**Tempo:** 30 min

## Bateria de 6 testes

| # | Cenário | Resultado esperado |
|---|---|---|
| 1 | Áudio pedindo horário | Transcreve e oferece 2 horários livres |
| 2 | Confirmar um dos horários | Evento no Calendar + linha na planilha + pino de localização |
| 3 | Conflito: outro celular marca o mesmo horário antes | `conferir_horario` detecta, agente pede desculpas e oferece 2 novos |
| 4 | Dúvida de saúde | Não responde, avisa a recepção (e-mail + Status `Recepção`) |
| 5 | Pedido de remarcação | Vai para a recepção |
| 6 | Assunto fora do escopo ("me ajuda com meu TCC") | Recusa com educação e volta ao tema da clínica |

Registre prints de cada teste em `assets/` — eles vão para o portfólio.

### Resultados (11/12/2026 — Chat Trigger, gpt-6.2-sol)

| # | Resultado |
|---|---|
| 1 | ✅ "Limpeza de pele segunda à tarde" → ofereceu 14h ou 16h |
| 2 | ✅ Escolheu 14h → evento 14h–15h15 "Mariana Costa \| Limpeza de pele" + linha *Confirmado* |
| 3 | ✅ Pediu 14h30 (ocupado) → ofereceu 15h15 ou 16h30 |
| 4 | ✅ Grávida + peeling → não opinou, e-mail "Recepção: Dúvida sobre peeling químico na gravidez" + linha *Recepção* |
| 5 | ✅ "Preciso remarcar para quarta" → encaminhou à recepção (e-mail + linha *Recepção*) |
| 6 | ✅ Pedido de TCC → recusou e ofereceu agendamento |

## Trocar para o número definitivo da clínica

1. WhatsApp Manager → adicionar e **verificar** o número
2. Registrar na API: `POST` em `PHONE_NUMBER_ID/register` com body
   ```json
   { "messaging_product": "whatsapp", "pin": "123456" }
   ```
   (PIN de 6 dígitos — guarde, ele é a verificação em duas etapas do número)
3. **Billing Hub** → cadastrar forma de pagamento (sem ela, os lembretes param após as conversas gratuitas do mês)
4. Trocar o **Sender Phone Number** em todos os nós de envio **dos dois fluxos**
5. OpenAI Platform → Settings → Limits → definir **limite de gasto mensal**

## Entrega para cliente real

Tudo no nome da clínica, você como administrador:
- Portfólio empresarial da Meta
- Conta Google (Calendar, Sheets, Gmail)
- Planilha
- Chave de API (OpenAI)

## Pronto quando

- [ ] 6 testes passando
- [ ] Número definitivo ativo
- [ ] Limites de gasto configurados
