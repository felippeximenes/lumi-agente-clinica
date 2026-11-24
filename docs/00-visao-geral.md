# Etapa 00 — Visão geral e preparação

**Tempo:** 15 min

## Objetivo

Deixar contas, repositório e anotações prontos antes de mexer no n8n.

## O que vamos construir

- **2 fluxos** no n8n:
  - `Agente da clínica` — atende no WhatsApp
  - `Lembretes` — roda todo dia às 10h
- **9 etapas** de construção + 1 de portfólio

## Contas necessárias

- [ ] Meta Business (Business Manager) + conta de desenvolvedor em developers.facebook.com
- [ ] Um **número de celular novo** (não pode estar ativo no app do WhatsApp)
- [ ] n8n Cloud (plano Starter) — timezone `America/Sao_Paulo`
- [ ] Anthropic Console (chave de API + limite de gasto)
- [ ] OpenAI Platform (chave de API para transcrição)
- [ ] Conta Google com Calendar, Sheets e Gmail

## Preparar o repositório (VSCode + GitHub)

```bash
git init lumi-agente-clinica
cd lumi-agente-clinica
mkdir docs prompts workflows assets
code .
```

No GitHub: crie o repositório `lumi-agente-clinica` (público, para portfólio) e conecte:

```bash
git remote add origin https://github.com/SEU_USUARIO/lumi-agente-clinica.git
git add . && git commit -m "chore: estrutura inicial"
git push -u origin main
```

## Arquivo de anotações local (não versionado)

Crie um `.env` na raiz só para guardar os IDs durante a construção (já está no `.gitignore`):

```env
META_APP_ID=
META_APP_SECRET=
WHATSAPP_PHONE_NUMBER_ID=
WHATSAPP_BUSINESS_ACCOUNT_ID=
WHATSAPP_PERMANENT_TOKEN=
ANTHROPIC_API_KEY=
OPENAI_API_KEY=
CLINICA_LAT=
CLINICA_LNG=
```

## Pronto quando

- [ ] Repositório criado e conectado ao GitHub
- [ ] Todas as contas acessíveis
- [ ] `.env` criado e **fora** do Git (`git status` não mostra ele)
