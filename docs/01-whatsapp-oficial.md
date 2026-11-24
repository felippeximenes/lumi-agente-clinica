# Etapa 01 — Número oficial do WhatsApp

**Tempo:** 25 min

## Objetivo

Ter um número na WhatsApp Cloud API com **token permanente** e as credenciais criadas no n8n.

## Passo a passo

### 1. Criar o App na Meta
- developers.facebook.com → **Create App**
- Caso de uso: **Connect with customers through WhatsApp**
- Vincule ao seu portfólio empresarial

### 2. Anotar os IDs (no `.env`)
| Dado | Onde encontrar |
|---|---|
| Phone Number ID | WhatsApp → API Setup |
| WhatsApp Business Account ID | WhatsApp → API Setup |
| App ID | App settings → Basic |
| App Secret | App settings → Basic → Show |

### 3. System User com token permanente
> O token que aparece no API Setup é **temporário** e expira em poucas horas. Não use em produção.

1. Business Settings → **Users → System users → Add**
2. Nome: `n8n-agenda` · Papel: **Admin**
3. **Assign assets** → selecione o App → permissão **Manage app**
4. **Generate token** → selecione o App e marque:
   - `business_management`
   - `whatsapp_business_management`
   - `whatsapp_business_messaging`
5. Copie o token para o `.env` (ele só aparece uma vez)

### 4. Credenciais no n8n
| Credencial | Usada em | Campos |
|---|---|---|
| **WhatsApp OAuth API** | WhatsApp Trigger | App ID + App Secret |
| **WhatsApp API** | Todos os outros nós do WhatsApp | Access Token (permanente) + Business Account ID |

## Pronto quando

- [ ] App criado com caso de uso WhatsApp
- [ ] System User `n8n-agenda` com token permanente
- [ ] 2 credenciais salvas e testadas no n8n

## Erros comuns

- Usar o token temporário → fluxo para de funcionar no dia seguinte
- Esquecer alguma das 3 permissões → erro 403/permissão ao enviar
