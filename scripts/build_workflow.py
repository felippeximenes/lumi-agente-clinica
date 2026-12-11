"""Gera workflows/agente-da-clinica.json (versão de teste com Chat Trigger).

IDs de agenda, planilha e e-mail ficam como placeholders para o JSON
poder ir ao GitHub. Depois de importar no n8n, selecione a agenda e a
planilha nas listas dos nós.
"""
import json
import pathlib
import uuid

ROOT = pathlib.Path(__file__).resolve().parents[1]
SYSTEM_PROMPT = (ROOT / "prompts" / "system-prompt.n8n.txt").read_text(encoding="utf-8")
TOOLS = {
    blk.split("\n", 1)[0].strip(): blk.split("\n", 1)[1].strip()
    for blk in (ROOT / "prompts" / "tool-descriptions.n8n.txt").read_text(encoding="utf-8").split("### ")
    if blk.strip()
}

CAL = {"__rl": True, "mode": "list", "value": "SUA_AGENDA_ID", "cachedResultName": "Lumi – Testes"}
SHEET_DOC = {"__rl": True, "mode": "list", "value": "SUA_PLANILHA_ID", "cachedResultName": "Agendamentos"}
SHEET_TAB = {"__rl": True, "mode": "list", "value": "gid=0", "cachedResultName": "Página1"}
WPP = "={{ $('Entrada').item.json.whatsapp }}"


def ai(key, desc, typ="string"):
    return f"={{{{ $fromAI('{key}', `{desc}`, '{typ}') }}}}"


def node(name, typ, version, pos, params, **extra):
    n = {"parameters": params, "id": str(uuid.uuid4()), "name": name,
         "type": typ, "typeVersion": version, "position": pos}
    n.update(extra)
    return n


nodes = [
    node("Chat de teste", "@n8n/n8n-nodes-langchain.chatTrigger", 1.1, [0, 0],
         {"options": {}}, webhookId=str(uuid.uuid4())),
    node("Entrada", "n8n-nodes-base.set", 3.4, [220, 0], {
        "assignments": {"assignments": [
            {"id": str(uuid.uuid4()), "name": "texto", "type": "string", "value": "={{ $json.chatInput }}"},
            {"id": str(uuid.uuid4()), "name": "whatsapp", "type": "string", "value": "5511999990000"},
            {"id": str(uuid.uuid4()), "name": "nome_perfil", "type": "string", "value": "Cliente Teste"},
            {"id": str(uuid.uuid4()), "name": "sessao", "type": "string", "value": "={{ $json.sessionId }}"},
        ]},
        "options": {},
    }, notesInFlow=True, notes="Na versão WhatsApp, este nó recebe os dados do WhatsApp Trigger."),
    node("Lumi", "@n8n/n8n-nodes-langchain.agent", 3.1, [460, 0], {
        "promptType": "define",
        "text": "={{ $json.texto }}",
        "options": {"systemMessage": "=" + SYSTEM_PROMPT, "maxIterations": 10},
    }),
    # v1.3 usa a Responses API (obrigatória para modelos com raciocínio + ferramentas)
    node("OpenAI", "@n8n/n8n-nodes-langchain.lmChatOpenAi", 1.3, [260, 260], {
        "model": {"__rl": True, "mode": "list", "value": "gpt-6.2-sol"},
        "builtInTools": {},
        "options": {},
    }),
    node("Memória", "@n8n/n8n-nodes-langchain.memoryBufferWindow", 1.3, [420, 260], {
        "sessionIdType": "customKey",
        "sessionKey": "={{ $('Entrada').item.json.sessao }}",
        "contextWindowLength": 20,
    }),
    node("ver_ocupados", "n8n-nodes-base.googleCalendarTool", 1.3, [580, 260], {
        "descriptionType": "manual", "toolDescription": TOOLS["ver_ocupados"],
        "resource": "calendar", "calendar": CAL,
        "timeMin": ai("inicio", "Início do intervalo em ISO 8601 com fuso -03:00"),
        "timeMax": ai("fim", "Fim do intervalo em ISO 8601 com fuso -03:00"),
        "options": {"outputFormat": "bookedSlots", "timezone": "America/Sao_Paulo"},
    }),
    node("conferir_horario", "n8n-nodes-base.googleCalendarTool", 1.3, [740, 260], {
        "descriptionType": "manual", "toolDescription": TOOLS["conferir_horario"],
        "resource": "calendar", "calendar": CAL,
        "timeMin": ai("inicio", "Início exato do horário em ISO 8601 com fuso -03:00"),
        "timeMax": ai("fim", "Fim exato do horário em ISO 8601 com fuso -03:00"),
        "options": {"outputFormat": "availability", "timezone": "America/Sao_Paulo"},
    }),
    node("marcar_horario", "n8n-nodes-base.googleCalendarTool", 1.3, [900, 260], {
        "descriptionType": "manual", "toolDescription": TOOLS["marcar_horario"],
        "calendar": CAL,
        "start": ai("inicio", "Início do procedimento em ISO 8601 com fuso -03:00"),
        "end": ai("fim", "Fim do procedimento em ISO 8601 com fuso -03:00"),
        "additionalFields": {
            "summary": ai("titulo", "Nome Completo | Procedimento"),
            "description": "=WhatsApp: {{ $('Entrada').item.json.whatsapp }}",
            "showMeAs": "opaque",
        },
    }),
    node("registrar_planilha", "n8n-nodes-base.googleSheetsTool", 4.5, [1060, 260], {
        "descriptionType": "manual", "toolDescription": TOOLS["registrar_planilha"],
        "operation": "append", "documentId": SHEET_DOC, "sheetName": SHEET_TAB,
        "columns": {
            "mappingMode": "defineBelow",
            "value": {
                "Nome": ai("nome", "Nome completo da cliente"),
                "WhatsApp": WPP,
                "Procedimento": ai("procedimento", "Procedimento pedido"),
                "Horário": ai("horario", "Data e hora no formato dd/mm/aaaa hh:mm, ou vazio"),
                "Status": ai("status", "Confirmado ou Recepção"),
                "Registrado em": "={{ $now.setZone('America/Sao_Paulo').toFormat('dd/LL/yyyy HH:mm') }}",
            },
            "matchingColumns": [],
            "schema": [
                {"id": c, "displayName": c, "required": False, "defaultMatch": False,
                 "display": True, "type": "string", "canBeUsedToMatch": True}
                for c in ["Nome", "WhatsApp", "Procedimento", "Horário", "Status", "Registrado em"]
            ],
        },
        "options": {"cellFormat": "RAW"},
    }),
    node("avisar_recepcao", "n8n-nodes-base.gmailTool", 2.1, [1220, 260], {
        "descriptionType": "manual", "toolDescription": TOOLS["avisar_recepcao"],
        "sendTo": "EMAIL_DA_RECEPCAO",
        "subject": "=Recepção: {{ $fromAI('assunto', `Resumo curto do pedido`, 'string') }}",
        "emailType": "text",
        "message": ai("mensagem", "Nome da cliente, o que ela pediu, preferência de horário e o WhatsApp dela"),
        "options": {"appendAttribution": False},
    }),
]

conn = lambda target, kind="main": {kind: [[{"node": target, "type": kind, "index": 0}]]}
connections = {
    "Chat de teste": conn("Entrada"),
    "Entrada": conn("Lumi"),
    "OpenAI": conn("Lumi", "ai_languageModel"),
    "Memória": conn("Lumi", "ai_memory"),
}
for t in ["ver_ocupados", "conferir_horario", "marcar_horario", "registrar_planilha", "avisar_recepcao"]:
    connections[t] = conn("Lumi", "ai_tool")

wf = {"name": "Lumi – Agente da clínica (teste)", "nodes": nodes, "connections": connections,
      "settings": {"executionOrder": "v1", "timezone": "America/Sao_Paulo"}, "pinData": {}}
out = ROOT / "workflows" / "agente-da-clinica.json"
out.write_text(json.dumps(wf, ensure_ascii=False, indent=2), encoding="utf-8")
print("ok", out)
