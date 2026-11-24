# Etapa 10 — Publicação no portfólio

## Objetivo

Transformar o projeto em uma peça de portfólio que mostre a solução sem expor segredos.

## 1. Exportar os fluxos sem credenciais

1. No n8n: menu do fluxo → **Download** → salve em `workflows/raw/` (pasta ignorada pelo Git)
2. Revise o JSON no VSCode e **apague/substitua**:
   - Phone Number ID, Business Account ID
   - E-mails reais, IDs de planilha e de agenda
   - Latitude/longitude e endereço reais
   - Números de telefone de teste
3. Salve a versão limpa como:
   - `workflows/agente-da-clinica.json`
   - `workflows/lembretes.json`

Busca rápida antes do commit (VSCode → Ctrl+Shift+F):
`EAA` · `sk-` · `@gmail` · `55119` · `spreadsheetId`

## 2. Material visual em `assets/`

- [ ] Print do canvas de cada fluxo
- [ ] GIF de uma conversa completa (áudio → 2 horários → confirmação → pino)
- [ ] Print da planilha preenchida (dados fictícios)
- [ ] Print do lembrete recebido

## 3. README

- Coloque o GIF logo abaixo do título
- Atualize o badge de status para `concluído`
- Adicione uma seção **Resultados / aprendizados** (o que você resolveria diferente, custos medidos nos testes)

## 4. Commits sugeridos (um por etapa)

```
feat(etapa-01): configura WhatsApp Cloud API e credenciais
feat(etapa-02): adiciona trigger e roteamento texto/áudio
feat(etapa-03): transcrição de áudio com gpt-transcribe
feat(etapa-04): AI Agent com Claude e memória por cliente
feat(etapa-05): ferramentas de agenda
feat(etapa-06): registro em planilha e envio de localização
feat(etapa-07): passagem para recepção por e-mail
feat(etapa-08): fluxo de lembretes com template utility
test(etapa-09): bateria de testes e checklist de entrega
docs: material de portfólio
```

## Pronto quando

- [ ] Nenhum segredo no histórico do Git
- [ ] README com GIF e arquitetura
- [ ] Repositório fixado (pinned) no seu perfil do GitHub
