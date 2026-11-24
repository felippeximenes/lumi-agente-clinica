# Etapa 03 — Áudio vira texto

**Tempo:** 15 min

## Objetivo

Transformar áudios do WhatsApp em texto para o agente entender.

## Por que HTTP Request e não o nó "Transcribe a Recording"?

O nó nativo usa o `whisper-1`. Chamando a API direto conseguimos usar o `gpt-transcribe`, mais preciso em português.

## Passo a passo (saída `áudio` do Switch)

### 1. WhatsApp Business Cloud — baixar mídia
| Campo | Valor |
|---|---|
| Resource | Media |
| Operation | Download |
| Media ID | `{{ $json.messages[0].audio.id }}` |

> O link retornado vale **5 minutos**.

### 2. HTTP Request — baixar o arquivo
| Campo | Valor |
|---|---|
| Method | GET |
| URL | `{{ $json.url }}` |
| Authentication | Predefined → **WhatsApp API** |
| Response Format | **File** |
| Put Output in Field | `data` |

### 3. HTTP Request — transcrever
| Campo | Valor |
|---|---|
| Method | POST |
| URL | `https://api.openai.com/v1/audio/transcriptions` |
| Authentication | Predefined → **OpenAI** |
| Body | **Form-Data** |

Parâmetros do Form-Data:

| Tipo | Name | Valor |
|---|---|---|
| n8n Binary File | `file` | Input Data Field Name: `data` |
| Form Data | `model` | `gpt-transcribe` |
| Form Data | `language` | `pt` |

### 4. Edit Fields (Set)
| Campo | Valor |
|---|---|
| `texto` | `{{ $json.text }}` |

### 5. Convergir
Ligue este Set **e** o Set da Etapa 02 na mesma entrada do AI Agent (próxima etapa). A partir daqui o fluxo não sabe mais se veio de texto ou áudio.

## Custo

~US$ 0,0045 por minuto de áudio.

## Pronto quando

- [ ] Enviar um áudio de teste gera o campo `texto` com a transcrição correta
