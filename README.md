# Lumi — Agente de IA para agendamento de clínicas de estética

> Atendente virtual (Telegram hoje, WhatsApp em breve) que entende texto e áudio, consulta o Google Agenda, oferece 2 horários livres, confirma o agendamento, registra na planilha, envia a localização da clínica e lembra a cliente um dia antes.

![status](https://img.shields.io/badge/status-em%20desenvolvimento-yellow)
![Telegram](https://img.shields.io/badge/canal-Telegram-26A5E4)
![n8n](https://img.shields.io/badge/n8n-Cloud-EA4B71)
![WhatsApp](https://img.shields.io/badge/WhatsApp-Cloud%20API-25D366)
![OpenAI](https://img.shields.io/badge/LLM-OpenAI%20GPT-412991)

<p align="center">
  <img src="assets/demo-telegram.gif" alt="Conversa com a Lumi no Telegram: áudio pedindo horário, reserva, pino de localização e encaminhamento à recepção" width="360">
</p>

<p align="center"><i>Áudio → 2 horários livres → reserva segura + pino da clínica → dúvida de saúde encaminhada à recepção (vídeo acelerado 2,5×)</i></p>

---

## O problema

Clínicas pequenas perdem clientes porque o WhatsApp fica sem resposta fora do horário, a recepção gasta horas trocando mensagens para achar um horário e as faltas acontecem por esquecimento.

## A solução

Um agente que:

1. Recebe mensagens de **texto e áudio** no número oficial da clínica
2. Transcreve áudios automaticamente
3. Consulta a agenda real da profissional e oferece **exatamente 2 horários livres**
4. Confere o horário de novo antes de marcar (evita conflito)
5. **Reserva com segurança** (grava, confere e desfaz se outra cliente pegou o mesmo horário), registra na **planilha** e envia o **pino de localização**
6. Passa para a recepção (por e-mail) tudo que for saúde, reclamação, remarcação ou fora do escopo
7. Envia **lembrete automático** um dia antes, às 10h

## Arquitetura

```
                 ┌──────────── Fluxo 1: Agente da clínica ────────────┐
WhatsApp ──► Trigger ──► Switch ──┬─ texto ─► Set(texto) ─┐
                                  └─ áudio ─► Download ─► OpenAI ─► Set(texto) ─┤
                                                                               ▼
                                                     AI Agent (GPT + memória)  
                                                     ├─ ver_ocupados        (Calendar)
                                                     ├─ conferir_horario    (Calendar)
                                                     ├─ marcar_horario      (Calendar)
                                                     ├─ registrar_planilha  (Sheets)
                                                     ├─ enviar_localizacao  (WhatsApp)
                                                     └─ avisar_recepcao     (Gmail)
                                                                               ▼
                                                              Resposta no WhatsApp

                 ┌──────────── Fluxo 2: Lembretes ────────────┐
Schedule 10h ─► Calendar (amanhã) ─► Filter "WhatsApp:" ─► Template lembrete_horario
```

## Stack

| Camada | Ferramenta |
|---|---|
| Orquestração | n8n Cloud (timezone `America/Sao_Paulo`) |
| Canal | Telegram Bot API (atual) · WhatsApp Cloud API (planejado) |
| LLM | OpenAI GPT (linha Sol; Luna como opção econômica) |
| Transcrição | OpenAI `gpt-transcribe` via HTTP Request |
| Agenda | Google Calendar |
| Registro | Google Sheets |
| Passagem humana | Gmail |

## Roteiro de construção

| # | Etapa | Tempo |
|---|---|---|
| 00 | [Visão geral e preparação](docs/00-visao-geral.md) | 15 min |
| 01 | [Número oficial do WhatsApp](docs/01-whatsapp-oficial.md) | 25 min |
| 02 | [Porta de entrada](docs/02-porta-de-entrada.md) | 15 min |
| 03 | [Áudio vira texto](docs/03-audio-para-texto.md) | 15 min |
| 04 | [O cérebro: AI Agent](docs/04-ai-agent.md) | 25 min |
| 05 | [Agenda e 2 horários](docs/05-agenda-e-horarios.md) | 20 min |
| 06 | [Confirmar, registrar e localização](docs/06-confirmar-registrar-localizacao.md) | 20 min |
| 07 | [Passagem para a recepção](docs/07-passagem-recepcao.md) | 10 min |
| 08 | [Lembrete um dia antes](docs/08-lembrete.md) | 25 min |
| 09 | [Testes e entrega](docs/09-testes-e-entrega.md) | 30 min |
| 10 | [Publicação no portfólio](docs/10-portfolio.md) | — |
| 11 | [Canal Telegram (alternativa gratuita)](docs/11-canal-telegram.md) | 20 min |

Apoio: [`prompts/system-prompt.md`](prompts/system-prompt.md) · [`prompts/tool-descriptions.md`](prompts/tool-descriptions.md) · [`CHECKLIST.md`](CHECKLIST.md)

## Estrutura do repositório

```
lumi-agente-clinica/
├── README.md
├── CHECKLIST.md
├── .gitignore
├── docs/          # um MD por etapa
├── prompts/       # system prompt e descrições das ferramentas
├── workflows/     # JSONs exportados do n8n (sem credenciais)
└── assets/        # prints e GIF de demonstração
```

## Custos estimados (mensal)

| Item | Valor de referência |
|---|---|
| n8n Cloud Starter | ~€ 20 (anual, 2.500 execuções) |
| WhatsApp lembrete (Utility) | ~R$ 0,035 por envio |
| WhatsApp respostas | grátis até 1.000 conversas/mês |
| OpenAI GPT (Sol) | ~US$ 1 / 1M tokens entrada · ~US$ 5 / 1M saída |
| Transcrição | US$ 0,0045 por minuto |

> Preços de referência de nov/2026. Confira os valores atuais antes de orçar para um cliente.

## Licença

MIT
