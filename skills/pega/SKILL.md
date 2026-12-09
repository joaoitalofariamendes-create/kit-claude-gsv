---
name: pega
description: Pega e executa a próxima tarefa que a outra conta do Claude deixou na fila .fila-contas desta pasta. Use quando o usuário disser "/pega", "pega a tarefa", "o que a outra conta mandou", "continua o que a conta 1/2 passou".
argument-hint: "[vazio = próxima tarefa; 'lista' = só listar]"
---

# Pega tarefa da outra conta

Script: `~/.claude/skills/passa/fila.sh`.

- `lista`: rode `bash ~/.claude/skills/passa/fila.sh pendentes` e mostre. Fim.
- Senão: `bash ~/.claude/skills/passa/fila.sh pega` (marca como em andamento e mostra o conteúdo + caminho em `ARQUIVO:`).
  Sem tarefa → diga isso e pare.
1. Leia os arquivos citados antes de agir; não refaça o que consta como feito e conferido.
2. Execute seguindo as regras do projeto (CLAUDE.md).
3. Ao terminar (ou se travar), registre o resultado pelo stdin:
   `bash ~/.claude/skills/passa/fila.sh feita "<ARQUIVO>" <<'FIM'` … (o que fez, arquivos, o que falta) `FIM`
   Se precisar devolver algo para a outra conta, use `/passa`.
4. Resuma ao usuário em poucas linhas.
