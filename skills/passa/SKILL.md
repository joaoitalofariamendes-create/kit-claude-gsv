---
name: passa
description: Envia uma tarefa (ou o estado do trabalho atual) para a outra conta do Claude que abre a mesma pasta, pela fila .fila-contas. Use quando o usuário disser "/passa", "passa pra outra conta", "manda pra conta 2/conta 1", "deixa pra outra conta fazer" ou quando o limite estiver acabando.
argument-hint: "[conta destino opcional] [o que a outra conta deve fazer; vazio = passar o trabalho atual]"
---

# Passa tarefa para a outra conta

Fila: pasta `.fila-contas` na raiz do projeto (um .md por tarefa). Script: `~/.claude/skills/passa/fila.sh`.

1. Descubra quem sou e a outra conta: `bash ~/.claude/skills/passa/fila.sh eu` e `... outra`.
   Se o usuário nomeou o destino (conta1, conta2, maraisa), use esse.
2. Escreva a tarefa autossuficiente (a outra conta NÃO vê esta conversa):
   - Objetivo em 1–2 frases; critério de pronto.
   - Feito até agora e conferido / pela metade.
   - Arquivos envolvidos (caminhos relativos) e decisões já tomadas.
   - Próximo passo concreto. Dúvidas abertas.
   Sem argumento = passar o trabalho em andamento desta conversa.
3. Grave pelo stdin, numa só chamada:
   `bash ~/.claude/skills/passa/fila.sh nova <destino> "<título curto>" <<'FIM'` … `FIM`
4. Responda em uma linha: título, destino e caminho do arquivo. A outra conta vê aviso automático ao abrir/enviar mensagem e pega com `/pega`.
