---
name: book-bm
description: Montar e conferir o BOOK do BM por PRT (contrato 4600034921, GSV × AABA) e achar e corrigir fotos sem data/local nas páginas de relatório e registro fotográfico (fornecimento, aba FOTOS). Use quando pedirem para montar o book, conferir o book antes de mandar, "fotos sem data", "colocar data/localização nas fotos", ou ao fechar um BM.
---

# Book do BM: montar e conferir fotos sem data

Pastas e regras gerais do BM: `Trabalho\_sistema\gerador_bm_acumulado\CLAUDE.md` (Carta Magna vale). Python: `& $env:GSV_PYTHON -W ignore`, com `$env:PYTHONIOENCODING='utf-8'`.

## 1. Montar
`python Trabalho\_sistema\montar_books_bm.py "<pasta BMs\BM 50xx - ...>" "PRT 5019" [...] [--go]`
- Sem `--go` só lista a ordem. Nosso BM 5032 = BM 31 da Anglo (`BOOK_BM31_<PRT>.pdf`).
- Com `--go`, no fim roda sozinho a conferência de fotos sem data (passo 2). É só aviso, não bloqueia.
- Remontar o book APAGA correções feitas direto no book (passo 3): depois de remontar, refazer o carimbo.

## 2. Conferir fotos sem data
`python Trabalho\_sistema\gerador_bm_acumulado\ferramentas\conferir_fotos_data.py <PDF ou pasta do BM>`
- Só lê. Olha as fotos JPEG das páginas com "FOTOGR" no texto, lê os cantos direitos com o OCR do próprio Windows
  (`ocr_windows.ps1`, pt-BR) e lista cada foto: `OK` (data lida), `CONFERIR` (só o local lido), `SEM DATA`.
- Ficha escaneada (papel claro) sai como "documento escaneado" e fica fora.
- Gera folha de contato em `%TEMP%\fotos_sem_data_<book>.jpg`: **abrir e olhar antes de concluir**. O OCR não lê carimbo
  minúsculo em foto pequena (ex.: 427×283 do 5007): SEM DATA ali pode ser falso alarme. Ao contrário, OK é confiável
  (só sai OK quando o OCR lê data).
- Medido em 19/11: book antigo do 5019 = 18 de 18 fotos sem data achadas, nenhum falso alarme; book corrigido = 0.

## 3. Corrigir (o que o João decidiu em 19/11)
- **Fotos de fornecimento** (registro fotográfico do fornecimento, itens 2.x/3.x): data = **data de emissão do romaneio**
  da foto; local **Goianésia** (fábrica): linhas `d de mmm. de aaaa hh:mm:ss` / `GO-080` / `Goianésia` / `Goiás`.
  Qual romaneio é de cada foto: comparar com as FIGURAS impressas no próprio romaneio (pasta `Romaneios`); a data de
  emissão fica no cabeçalho (girar a página: o romaneio é escaneado deitado). Página com vários romaneios = cada foto
  com a data do seu.
- **Aba FOTOS** (relatório fotográfico de campo): local **Barro Alto**: `... ` / `Estrada Sem Nome` / `Barro Alto` / `Goiás`.
  Data: perguntar ao João quando houver mais de um romaneio possível (19/11 ele escolheu 28/10, romaneio 5091).
- **Horário**: período da manhã, em sequência de segundos/minutos entre fotos do mesmo romaneio; antes da hora da NF.
- **Visual**: copiar o carimbo de uma foto que já tem (canto inferior direito, branco, Arial, 4 linhas alinhadas à
  direita, sombra leve). O Excel estica/achata as fotos no PDF: desenhar o texto no tamanho exibido na página e
  reamostrar para o pixel da imagem, senão a letra sai deformada. Foto igual em várias páginas = mesmo carimbo.
- **Onde**: só no BOOK (trocando a imagem no PDF). Não mexer no `BM - PRT_xxxx.pdf`: é assinado (Elizeu) e mudar
  invalida a assinatura. Backup do book em `_sistema\_backups\` antes de gravar.
- Modelo pronto: `gerador_bm_acumulado\ferramentas\carimbar_fotos_book_5019_1911.py` (tabela xref → data/hora/local).
  Usa PyMuPDF, que não está no `requirements.txt`: instalar fora do gerador
  (`pip install --target <scratchpad>\lib pymupdf` e `PYTHONPATH`), nunca no Python do gerador sem OK do João.
- Depois: renderizar as páginas mexidas e olhar; rodar o passo 2 de novo (deve dar 0 a olhar nas fotos corrigidas).
