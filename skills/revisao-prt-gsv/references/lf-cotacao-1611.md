# LF a partir de cotação de fornecedor (PRT 5067, 16/11/2026)

Procedimento repetível quando chega uma cotação (PDF) para substituir itens da Lista de Fornecimento (LF-GSV-XXXX-26) e
revisar a PRT.

## Regras confirmadas pelo João
- **Perguntar/conferir quais itens da LF ficam.** Na 5067 os itens 1.1–1.18 (montagem de painéis NR12) ficavam "da forma
  que estavam"; só os componentes antigos foram trocados. Não presumir que a LF inteira é cópia errada de outra PRT.
- **Preço = ARRED(custo × 1,85; 2)** = custo × 1,25 (taxa adm., cláusula 7.1.1) × (1 + 19% ICMS + 9,75% IPI + 1,65% PIS +
  7,60% COFINS + 10% FRETE), aditivo. É a regra das LFs 5053/5055/5065/5069. O cálculo "pela lei" (ICMS por dentro,
  PIS/COFINS sem ICMS, sem IPI, ×1,8706) foi feito e descartado: só usar se pedirem.
- Descrição da linha (2 linhas, altura 45): `<descrição da cotação> - MARCA: <marca>` + quebra +
  `VALOR: (<custo> + 25% TAXA ADMINISTRATIVA) + 19% ICMS + 9.75% IPI + 1.65% PIS + 7.60% COFINS + 10% FRETE. = <preço>`.
  Custo com 3 casas quando a cotação tiver (ex.: 23,803). Unidade PC → PÇ, MT → M. Item como texto (`'1.19`).
- Numeração continua depois dos itens mantidos (1.19…). Inserir linhas dentro da faixa do SUM (copiar formato da linha
  de item) para o total expandir sozinho.

## Revisão
- PRT emitida (mesmo só assinada pela GSV) → nova revisão (r1): congelar J/L da linha anterior (valor e data), linha nova
  "Revisão da lista de fornecimento do item 6.1 conforme cotação de materiais (LF-GSV-XXXX-26 rev. 1)", J6 = data,
  K40 (6.1) = total da LF, K40:L40 em amarelo, apagar nomes @RISK de simulação. Nome `PRT-GSV-DOP-B-2026-XXXX-r1.xlsx/.pdf`.
- LF: folha de rosto com linha da rev. 1 (AND/B/"REVISÃO CONFORME COTAÇÃO"), F3 data, G7 rev. PDF da LF = só a aba de
  itens (como o original), sem a folha de rosto. Manter o título original da LF.
- Memorial: `Memorial de Cálculo LF-GSV-XXXX-26 revN.xlsx` (Resumo, Premissas com alíquotas editáveis, Memorial item a
  item com NCM/código/marca, aba dos itens mantidos). Na 5067 os itens mantidos eram base inteira × 1,5625 (origem não
  documentada).

## Armadilhas
- Excel COM com `SaveAs` final direto na pasta de destino: salvar no scratch grava o caminho `...\Temp\claude\...` em
  `workbook.xml` (absPath). Varrer o xlsx por "claude|codex|Local.Temp" antes de entregar.
- Arquivo aberto em outra máquina (`~$` no Drive, sem Excel local): não sobrescrever; preparar no scratch e trocar quando
  fecharem. Ao trocar, avisar que edições salvas depois da cópia se perdem (versão anterior no "Gerenciar versões").
- `itens.tsv` escrito por redirecionamento sai em cp1252 no Windows; ler com o encoding certo.
- Apagar arquivo em PROPOSTA só com pedido explícito e depois de conferir hash da cópia em Desatualizado.
