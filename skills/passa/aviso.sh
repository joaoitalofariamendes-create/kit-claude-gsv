#!/bin/bash
# Gancho SessionStart/UserPromptSubmit: avisa se há tarefa da outra conta esperando esta.
L="$(bash "$(dirname "$0")/fila.sh" pendentes 2>/dev/null)"
[ -n "$L" ] && printf 'FILA ENTRE CONTAS: há tarefa(s) para esta conta (%s):\n%s\nAvise o usuário em uma linha e sugira /pega (não execute sem ele pedir).\n' "$(bash "$(dirname "$0")/fila.sh" eu)" "$L"
exit 0
