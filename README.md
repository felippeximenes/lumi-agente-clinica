# Lumi — Agente de IA para agendamento de clínicas de estética

> Atendente virtual que conversa por **texto e áudio**, consulta a agenda real, oferece **2 horários livres**, reserva **sem horário duplicado**, registra na planilha, envia a **localização** da clínica, passa para a recepção o que não é papel de robô e **lembra a cliente um dia antes**.

![status](https://img.shields.io/badge/status-MVP%20funcionando-brightgreen)
![Telegram](https://img.shields.io/badge/canal-Telegram-26A5E4)
![WhatsApp](https://img.shields.io/badge/WhatsApp-em%20breve-lightgrey)
![n8n](https://img.shields.io/badge/n8n-Cloud-EA4B71)
![OpenAI](https://img.shields.io/badge/LLM-OpenAI%20GPT-412991)

<p align="center">
  <img src="assets/demo-telegram.gif" alt="Conversa com a Lumi no Telegram: áudio pedindo horário, reserva, pino de localização e encaminhamento à recepção" width="360">
</p>

<p align="center"><i>Áudio → 2 horários livres (desviando de um já ocupado) → reserva + pino da clínica → dúvida de saúde encaminhada à recepção · vídeo acelerado 2,5×</i></p>

---

## O problema

Clínicas pequenas perdem clientes porque a mensagem fica sem resposta fora do horário, a recepção gasta horas trocando mensagens para achar um horário livre e as faltas acontecem por esquecimento.

## O que a Lumi faz

| | Funcionalidade | Status |
|---|---|---|
| 💬 | Conversa por **texto** com memória por cliente | ✅ |
| 🎙️ | Entende **áudio** (transcrição automática) | ✅ |
| 📅 | Consulta a agenda real e oferece **exatamente 2 horários livres** | ✅ |
| 🔒 | **Reserva segura**: grava, confere e desfaz se outra cliente pegou o mesmo horário | ✅ |
| 📊 | Registra cada agendamento numa **planilha** | ✅ |
| 📍 | Envia o **pino de localização** da clínica após confirmar | ✅ |
| 🧑‍💼 | Passa para a **recepção** (e-mail) saúde, remarcação, reclamação e dúvidas fora da tabela | ✅ |
| ⏰ | **Lembrete automático** um dia antes, às 10h | ✅ |
| 🛟 | Responde com educação quando algum passo falha, em vez de ficar em silêncio | ✅ |
| 📱 | Canal **WhatsApp oficial** | ⏳ aguardando liberação da Meta |

## Arquitetura

Três fluxos no n8n:

```
┌─────────────────────────── 1. Lumi – Telegram ───────────────────────────┐
Telegram ─► É áudio? ─┬─ sim ─► Baixar áudio ─► Ajustar formato ─► Transcrever ─┐
                      └─ não ────────────────────────────────────────────────────┤
                                                                                 ▼
                                      Entrada ─► Lumi (GPT + memória) ─► Responder
                                                  ├─ ver_ocupados        Google Calendar
                                                  ├─ conferir_horario    Google Calendar
                                                  ├─ reservar_horario    ► sub-fluxo 2
                                                  ├─ registrar_planilha  Google Sheets
                                                  ├─ enviar_localizacao  Telegram
                                                  └─ avisar_recepcao     Gmail
                     (qualquer falha) ─────────────────────────────► Responder erro

┌──────────────────── 2. Lumi – Reservar horário (sub-fluxo) ───────────────────┐
Criar evento ─► Eventos no horário ─► Checar conflito ─┬─ conflito ─► Desfazer ─► reservado=false
                                                       └─ livre ──────────────► reservado=true

┌──────────────────────────── 3. Lumi – Lembretes ─────────────────────────────┐
Todo dia 10h ─► Agendamentos de amanhã ─► Só clientes ─► Dados do lembrete ─► Enviar lembrete
```

### Por que "grava primeiro, confere depois"?

Conferir se um horário está livre e gravar a reserva são dois passos separados. Com várias clientes ao mesmo tempo, duas podem conferir o mesmo horário no mesmo segundo e as duas marcarem.
Na Lumi, a reserva é gravada e **logo em seguida** a agenda é consultada: se existir outro evento no mesmo intervalo, a própria reserva é desfeita e a cliente recebe 2 novas opções. No pior caso, as duas se desfazem — **nunca** ficam duas clientes no mesmo horário. Detalhes em [`workflows/reservar-horario.md`](workflows/reservar-horario.md).

> Ideia que surgiu de um comentário no LinkedIn sobre a primeira versão do projeto. 🙌

## Stack

| Camada | Ferramenta |
|---|---|
| Orquestração | n8n Cloud (timezone `America/Sao_Paulo`) |
| Canal | Telegram Bot API (atual) · WhatsApp Cloud API (planejado) |
| LLM | OpenAI GPT (linha Sol) via Responses API, AI Agent v3 |
| Transcrição | OpenAI `gpt-transcribe` |
| Agenda | Google Calendar |
| Registro | Google Sheets |
| Passagem humana | Gmail |

## Testes

Bateria completa documentada em [`docs/09-testes-e-entrega.md`](docs/09-testes-e-entrega.md) e [`docs/11-canal-telegram.md`](docs/11-canal-telegram.md).

| Cenário | Resultado |
|---|---|
| Pedido por áudio | ✅ Transcreve e oferece 2 horários |
| Escolha + nome | ✅ Reserva, planilha e pino |
| Horário já ocupado | ✅ Oferece alternativas |
| Duas reservas no mesmo horário | ✅ A segunda é desfeita automaticamente |
| Dúvida de saúde (gravidez, isotretinoína) | ✅ Não opina, encaminha à recepção e mantém a reserva |
| Remarcação | ✅ Encaminha à recepção |
| Pedido fora do assunto | ✅ Recusa com educação |
| Lembrete do dia seguinte | ✅ Entregue no Telegram |
| Falha em algum passo | ✅ Cliente recebe mensagem amigável |

## Próximos passos

- [ ] **WhatsApp oficial** — trocar os nós do Telegram pelos do WhatsApp Cloud API (aguardando liberação do app na Meta)
- [ ] **Cancelamento e remarcação pelo próprio agente**, com confirmação da cliente
- [ ] **Painel para a clínica**: agendamentos do dia, taxa de faltas e conversas encaminhadas
- [ ] **Configuração por clínica** (procedimentos, preços, horários) fora do prompt, para atender várias clínicas
- [ ] **Avaliação automática** das conversas (n8n Evaluations) para medir qualidade a cada mudança de prompt

## Documentação passo a passo

| # | Etapa |
|---|---|
| 00 | [Visão geral e preparação](docs/00-visao-geral.md) |
| 01 | [Número oficial do WhatsApp](docs/01-whatsapp-oficial.md) |
| 02 | [Porta de entrada](docs/02-porta-de-entrada.md) |
| 03 | [Áudio vira texto](docs/03-audio-para-texto.md) |
| 04 | [O cérebro: AI Agent](docs/04-ai-agent.md) |
| 05 | [Agenda e 2 horários](docs/05-agenda-e-horarios.md) |
| 06 | [Confirmar, registrar e localização](docs/06-confirmar-registrar-localizacao.md) |
| 07 | [Passagem para a recepção](docs/07-passagem-recepcao.md) |
| 08 | [Lembrete um dia antes](docs/08-lembrete.md) |
| 09 | [Testes e entrega](docs/09-testes-e-entrega.md) |
| 10 | [Publicação no portfólio](docs/10-portfolio.md) |
| 11 | [Canal Telegram](docs/11-canal-telegram.md) |

Apoio: [`prompts/`](prompts/) · [`workflows/`](workflows/) · [`CHECKLIST.md`](CHECKLIST.md)

## Estrutura do repositório

```
lumi-agente-clinica/
├── README.md
├── CHECKLIST.md
├── docs/          # um MD por etapa
├── prompts/       # system prompt e descrições das ferramentas
├── workflows/     # fluxos do n8n (sem credenciais) e documentação do sub-fluxo de reserva
├── scripts/       # gerador do JSON do fluxo de teste
└── assets/        # GIF de demonstração
```

## Custos de referência

| Item | Valor |
|---|---|
| n8n Cloud Starter | ~€ 20/mês (anual) |
| Telegram | grátis |
| OpenAI GPT (Sol) | ~US$ 1 / 1M tokens de entrada · ~US$ 5 / 1M de saída |
| Transcrição de áudio | US$ 0,0045 por minuto |
| WhatsApp (quando ativo) | respostas grátis até 1.000 conversas/mês · lembrete ~R$ 0,035 |

> A clínica de demonstração ("Clínica Bella Pele"), seus preços e endereço são fictícios.

## Licença

MIT
