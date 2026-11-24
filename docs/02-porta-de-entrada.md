# Etapa 02 — Porta de entrada

**Tempo:** 15 min

## Objetivo

Receber mensagens do WhatsApp no n8n e separar texto de áudio.

## Passo a passo

### 1. Criar o fluxo
- Nome: **Agente da clínica**
- Settings → Timezone: `America/Sao_Paulo`

### 2. WhatsApp Trigger
- Credencial: **WhatsApp OAuth API**
- Trigger On: **Messages**
- Em **Receive Message Status Updates**, remova o `All` → assim avisos de entregue/lido não disparam o fluxo

### 3. Switch (modo Rules)
| Saída | Condição |
|---|---|
| `texto` | `{{ $json.messages[0].type }}` igual a `text` |
| `áudio` | `{{ $json.messages[0].type }}` igual a `audio` |
| fallback *(opcional)* | Options → Fallback Output = **Extra Output** → responder "Por enquanto consigo ler só texto e áudio 🙂" para fotos/figurinhas |

### 4. Edit Fields (Set) na saída `texto`
| Campo | Valor |
|---|---|
| `texto` | `{{ $json.messages[0].text.body }}` |

### 5. Publicar e inscrever o webhook
1. **Publique** o fluxo (isso registra a URL do webhook na Meta)
2. Abra o **Graph API Explorer**, selecione o App e o token
3. `POST` em `WHATSAPP_BUSINESS_ACCOUNT_ID/subscribed_apps`
4. Resposta esperada:
   ```json
   { "success": true }
   ```

## ⚠️ Atenção

Não fique alternando entre a URL de **teste** e a **publicada**: a Meta guarda só uma, e a última registrada substitui a outra. Depois de publicar, teste sempre com o fluxo publicado.

## Pronto quando

- [ ] Mandar "oi" do seu celular aparece em **Executions**
- [ ] Mensagem de texto sai pela saída `texto` com o campo `texto` preenchido
- [ ] Status de leitura **não** gera execução
