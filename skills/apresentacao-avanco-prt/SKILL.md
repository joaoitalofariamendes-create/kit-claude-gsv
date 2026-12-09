---
name: apresentacao-avanco-prt
description: Gera apresentações em PowerPoint (.pptx) do avanço financeiro das PRTs do contrato 4600034921 (GSV × AABA), com curva S por BM, no visual GSV, salvas na Área de Trabalho. Use quando pedirem apresentação, slides, PowerPoint ou "curva" de avanço financeiro, medido, saldo ou faturamento de uma ou mais PRTs.
---

# Apresentação de avanço financeiro por PRT

Feita pela primeira vez em 29/10/2026 para a Maraísa: 4 arquivos (5042+5043, 5019, 5007, 5008). Antes de começar, leia
as memórias `apresentacoes-avanco-financeiro-2910` e `apresentacoes-pptx-na-area-de-trabalho`, do projeto gerador.

## O que ela quer

- Arquivos **.pptx na Área de Trabalho** (`C:\Users\GSV\Desktop`), um por apresentação. Não use o tipo Slides do
  claude.ai.
- O **mínimo de slides**: um por PRT. "O pessoal aqui gosta de curvas."
- **Visual GSV 2.0** (skill `gsv-design`):
  - papel branco, tinta #1C2433, navy #283C78;
  - laranja #F06428 só na série de destaque (a projeção);
  - fonte Segoe UI;
  - um número herói (o % medido);
  - uma frase-veredito: `[fato] — [consequência]. [ritmo/saldo].`
- Números e rótulos: ela explica na reunião. Aponte uma vez uma inconsistência que encontrar e não insista.

## O slide (um por PRT)

1. Faixa de cima: "Contrato 4600034921 · Avanço financeiro · posição em dd/mm/aaaa"; título "PRT nnnn · nome curto";
   % do contratado medido à direita.
2. Veredito em 2 linhas: medido até a data, o fechamento projetado do BM em andamento e o ritmo médio dos últimos 3 BMs
   com os meses que o saldo dura.
3. Faixa de KPIs com valores exatos (sem arredondar): Contratado · Medido até o BM anterior · BM atual até dd/mm ·
   Projeção até o fim do ciclo · Saldo após o BM.
4. **Gráfico nativo do PowerPoint (editável)**, combinado:
   - barras do valor medido no mês;
   - linha navy do acumulado, com rótulos "R$ x,xx mi", sem rótulo no ponto "Início";
   - linha laranja tracejada da projeção;
   - linha cinza tracejada do contratado.
   - O valor da projeção e o do contratado vão no nome da série, na legenda.
5. Rodapé: a fonte dos dados e a revisão da proposta usada como contratado.
6. Notas do apresentador: o valor medido em cada BM.

## Dados (nunca invente: tudo vem destes arquivos)

- **Histórico mensal:** a linha 10 do BM Acumulado de cada BM (N = acumulado anterior, P = mês, R = acumulado).
  - Arquivos: `Arquivos Erica\BMs 2026\MES mm-2026 - BM 50xx\...`, `C:\Users\GSV\Desktop\Trabalho\BMs\BM 50xx - Mmm-aaaa\PRT nnnn\` (pasta de cada mês; diga qual
    ciclo foi consultado).
  - Um BM sem arquivo: o mês dele = N do BM seguinte − R do anterior.
  - Abrir com `comum.aba_acumulado`.
  - A soma dos meses tem de bater com o realizado do painel (assert).
- **BM em andamento:** `acompanhamento\dados.json` do painel. `ciclo` = até o último dia com RDO; `proj` = projeção até
  o fim do ciclo. Rodar o painel antes, se houver RDOs novos.
- **Contratado:** a proposta APROVADA. Uma revisão emitida e ainda sem assinatura vai como nota no rodapé.
  - Aprovadas em 29/10: 5042 R2, 5043 R.2.
  - Sem assinatura: 5008 r4, 5019 r2, 5007 r4 (esta com o mesmo total).
- Período do BM 50nn: 06/(m−1) a 05/m, com m = nn − 21.

## Como gerar

Use os scripts de 05/11 em `_codex\0511_apresentacoes`: `dados_ppt.py` + `gerar_ppt.js`, generalizados.
- A data e o contratado vêm do dados.json.
- PRT sem medição no mês ganha o gráfico medido × saldo por grupo (caso 5037).

Os de 29/10 ficam em `C:\Users\GSV\Desktop\Trabalho\_sistema\_codex\2910_apresentacoes`:
- `gerar_decks.py`: dados das PRTs (`PRTS`: início, contratado, revisão, `meses`; `REALIZADO_BM31`; `POS`/`FIM`) e
  formatação.
- `dados_ppt.py`: gera `ppt_dados.json`.
- `gerar_ppt.js`: gera os .pptx com pptxgenjs, aplica o tema e limpa os pontos vazios do gráfico.

Passos:
1. Copiar a pasta para o scratchpad. Atualizar `meses` (o BM novo fechado), o realizado, a data da posição e os
   rótulos "BM 31"/"BM 32" (ainda escritos à mão nos textos; generalize se for mexer).
2. `python dados_ppt.py`.
3. pptxgenjs não está instalado globalmente: em uma pasta de trabalho, `npm init -y && npm install pptxgenjs@3`.
4. Rodar com `NODE_PATH=<pasta>/node_modules` e `SKILL_PPTX=<pasta da skill pptx>`, porque o `apply_theme.js` da skill
   pptx é usado: `node gerar_ppt.js <saída>`.
5. **Conferir no PowerPoint via COM.** Aqui não há LibreOffice. Abrir cada arquivo com
   `Presentations.Open(path, -1, 0, 0)` e exportar cada slide com `Slide.Export(png, "PNG", 1600, 900)`.
   - Contar os gráficos nativos (`Shape.HasChart -eq -1`).
   - Ver cada imagem: título alinhado, nada cortado, rótulos sem sobreposição.
   - Se o PowerPoint não abrir o arquivo, o XML do gráfico está errado: corrija no gerador.
6. Copiar para a Área de Trabalho sem sobrescrever às cegas (se já existir, perguntar). Copiar também os scripts
   atualizados para uma pasta nova em `_codex`.
7. Registrar na memória do gerador: os números e o que mudou.

## Armadilhas já encontradas

- Um `.replace(".", ",")` aplicado à frase inteira troca o ponto final por vírgula: formate só o número.
- No pptxgenjs um ponto vazio vira `<c:v></c:v>`. O gerador remove esses pontos depois de gravar (lacuna correta).
- O placeholder de título sai centralizado: ponha `align: "left"`.
- Em Python, um caminho com `\2910` dentro de string normal vira caractere de controle: use string raw (`r"..."`).
