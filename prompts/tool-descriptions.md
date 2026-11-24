# Descrições das ferramentas

> Em cada Tool do n8n: **Tool Description → Set Manually** e cole o texto correspondente. Descrições claras fazem o modelo escolher a ferramenta certa.

## ver_ocupados
```
Lista os horários JÁ OCUPADOS na agenda da profissional em um intervalo de datas. Use antes de sugerir horários, para descobrir quais faixas estão livres. Informe início e fim do intervalo no formato ISO, fuso America/Sao_Paulo.
```

## conferir_horario
```
Confere se UM horário exato está livre. Use sempre logo antes de marcar, com o início e o fim exatos do procedimento escolhido pela cliente. Se retornar ocupado, não marque.
```

## marcar_horario
```
Cria o agendamento na agenda. Use somente depois de conferir_horario confirmar que está livre e a cliente ter confirmado nome, procedimento, dia e hora. Título no formato "Nome Completo | Procedimento". Início e fim em ISO, fuso America/Sao_Paulo, respeitando a duração do procedimento.
```

## registrar_planilha
```
Registra uma linha na planilha Agendamentos. Use após marcar um horário (Status "Confirmado") ou ao passar o atendimento para a recepção (Status "Recepção"). Horário no formato dd/mm/aaaa hh:mm.
```

## enviar_localizacao
```
Envia à cliente o pino de localização da clínica no WhatsApp. Use uma vez, logo após confirmar um agendamento.
```

## avisar_recepcao
```
Envia e-mail para a recepção quando o atendimento precisa de uma pessoa (saúde, remarcação, cancelamento, reclamação, preços fora da lista ou dúvidas sem resposta). Inclua nome da cliente, o que ela pediu, preferência de horário se houver, e o WhatsApp dela.
```
