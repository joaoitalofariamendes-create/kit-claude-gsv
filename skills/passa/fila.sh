#!/bin/bash
# Fila de tarefas entre contas do Claude que abrem a mesma pasta.
# Uso: fila.sh eu | outra | pendentes [quem] | nova <para> <titulo> (corpo no stdin) | pega | feita <arquivo> (nota no stdin)
set -u
RAIZ="${CLAUDE_PROJECT_DIR:-$PWD}"; F="$RAIZ/.fila-contas"
mkdir -p "$F/feitas"; [ -f "$F/.gitignore" ] || echo '*' > "$F/.gitignore"
cfg="${CLAUDE_CONFIG_DIR:-}"; cfg="$(printf %s "$cfg" | tr "\\\\" /)"; cfg="${cfg%/}"; base="${cfg##*/}"
case "$base" in ""|.claude) EU=conta1 ;; .claude-esposa) EU=maraisa ;; .claude-*) EU="${base#.claude-}" ;; *) EU="$base" ;; esac
case "$EU" in conta1) OUTRA=conta2 ;; *) OUTRA=conta1 ;; esac
cmd="${1:-pendentes}"; shift || true
case "$cmd" in
  eu) echo "$EU" ;;
  outra) echo "$OUTRA" ;;
  pendentes)
    q="${1:-$EU}"; ls "$F"/*_para-"$q".md 2>/dev/null | while read -r a; do echo "- $(basename "$a"): $(sed -n 's/^# //p' "$a" | head -1)"; done
    ls "$F"/*_para-"$q".andamento.md 2>/dev/null | while read -r a; do echo "- (em andamento) $(basename "$a")"; done ;;
  nova)
    para="$1"; shift; titulo="$*"; arq="$F/$(date +%Y%m%d-%H%M%S)_de-${EU}_para-${para}.md"
    { echo "# $titulo"; echo; echo "De: $EU | Para: $para | Criada: $(date '+%d/%m/%Y %H:%M')"; echo; cat; } > "$arq"; echo "$arq" ;;
  pega)
    a="$(ls "$F"/*_para-"$EU".md 2>/dev/null | head -1)"; [ -z "$a" ] && { echo "Nenhuma tarefa para $EU."; exit 0; }
    n="${a%.md}.andamento.md"; mv "$a" "$n"; echo "ARQUIVO: $n"; echo; cat "$n" ;;
  feita)
    a="$1"; { echo; echo "## Resultado ($EU, $(date '+%d/%m/%Y %H:%M'))"; echo; cat; } >> "$a"
    d="$F/feitas/$(basename "${a%.andamento.md}").md"; mv "$a" "$d"; echo "$d" ;;
  *) echo "comando desconhecido: $cmd" >&2; exit 1 ;;
esac
