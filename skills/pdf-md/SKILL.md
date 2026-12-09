---
name: pdf-md
description: Lê PDF convertido em texto/Markdown (cache) em vez do PDF, gastando muito menos tokens, principalmente em PDF longo (BM, book, PQ, memorial, NF, RDO, norma). Já é automático pelo hook do Read; use esta skill quando o hook mandar ler o .md, para PDF fora do Read (script, lote, Grep em vários PDFs) ou quando precisar de títulos e tabelas em Markdown (--layout).
---

# pdf-md: PDF em texto para economizar tokens

## Como funciona (automático)
Hook `PreToolUse` no Read (`settings.json`): Read de `.pdf` → o hook converte (o PDF todo ou só as `pages` pedidas) e
nega o Read com o caminho do `.md` no cache `~/.claude/cache/pdf-md`. Leia o `.md` indicado.
- `.md` grande → Read com `offset`/`limit`, ou Grep nele (achar a PRT, o item, o valor) e ler só o trecho.
- Página sem texto (escaneada, foto, desenho) → listada na mensagem; ler essa página como imagem (Read com `pages`).
- Precisa do visual (foto, carimbo, assinatura, layout) → repetir exatamente o mesmo Read em até 10 min: passa.
- PDF todo escaneado → o hook deixa passar direto (só dá para ler como imagem).
- Qualquer erro no hook → o Read segue normal (falha aberta). Desligar numa sessão: `PDF_MD_DESLIGADO=1`.

## Uso manual
```
python ~/.claude/skills/pdf-md/pdf_md.py "ARQ.pdf"                    # tudo, modo linhas (rápido)
python ~/.claude/skills/pdf-md/pdf_md.py "ARQ.pdf" --paginas 1-20,35  # só essas páginas
python ~/.claude/skills/pdf-md/pdf_md.py "ARQ.pdf" --layout           # Markdown com títulos/tabelas (lento)
python ~/.claude/skills/pdf-md/pdf_md.py "ARQ.pdf" --forcar           # refaz ignorando o cache
```
Imprime o caminho do `.md` e um JSON (páginas, páginas sem texto, caracteres, segundos).

## Modos
- **linhas** (padrão, ~0,01 s/pág.): cada linha do `.md` = linha visual do PDF; ` | ` separa colunas distantes.
  Mantém a linha da tabela inteira (código CMS | item | descrição | unid. | quant. | valores). Bom para BM, PQ, book,
  NF, RDO, memorial, contrato.
- **--layout** (pymupdf4llm, 1 a 5 s/pág.): Markdown com títulos e tabelas `| |`. Usar só quando a estrutura importar
  (documento com seções, tabela simples). Em tabela de BM gerada do Excel pode partir palavras entre colunas.

## Cuidados (Carta Magna: precisão)
- Número crítico (valor de BM, quantidade, preço): conferir na planilha de origem ou na imagem da página antes de usar.
  Célula de várias linhas vira linhas separadas: a descrição pode quebrar acima/abaixo da linha dos números.
- O `.md` fica só no cache local; nunca ao lado do PDF (pasta de origem intacta). Cache é por caminho + tamanho + data:
  PDF alterado gera `.md` novo.
- Dependências: `pymupdf` (modo linhas) e `pymupdf4llm` (modo layout), pelo pip.
