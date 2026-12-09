---
name: nf-rm-romaneio
description: Use quando pedirem para montar a planilha NF-RM do André (pedido de emissão de NF ao Wagner) a partir de um e-mail "Emissão NF - Romaneio 26-XXXX - PRT_XXXX" do Mateus, para responder esse e-mail, ou para decidir item da PQ, 6.1, peso em kg ou tipo de NF de material de fornecimento do contrato 4600034921 (GSV × AABA).
---

# Planilha NF-RM de romaneio (fornecimento)

O Mateus pede a NF de um romaneio. A planilha `NF-RM-<romaneio>-<PRT>.xlsx` diz ao Wagner o que vai na NF, com que
item, quantidade e preço. **A NF já tem que sair com o valor certo, fiel à PQ.**

Regras e decisões: memória `nf-rm-planilhas-1711` do gerador_bm_acumulado. Dúvida = questionário com o impacto em
R$, nunca chute.

## Onde está cada coisa

| O quê | Onde |
|---|---|
| E-mail do Mateus e DANFEs do fornecedor | Gmail da GSV: `_sistema\gmail_gsv\gmail_gsv.py buscar/ler/anexos` (só lê e cria rascunho) |
| Romaneio `.xls` (coluna ITEM DA PROPOSTA) | `G:\…\ROMANEIOS DE ENTREGA 2026\ROMANEIO DE ENTREGAS 2026\26-XXXX - ROMANEIO_PRT_XXXX.xls`. Ler com `scripts/xls_txt.py` (Excel COM; arquivo de ~46 MB) |
| PQ contratual completa | aba `PQ` do xlsx da PRT (ex.: `PRT_5008…\PROPOSTA\PRT-GSV-5008_r4….xlsx`), coluna preço Barro Alto |
| PRT **aprovada** (vale para o BM) | `Desktop\Trabalho\BMs\BM 50xx\PRT xxxx\*.pdf`. Não confie na revisão mais nova da pasta PROPOSTA |
| Saldo já medido | `gerador_bm_acumulado\acompanhamento\dados.json` (painel) |
| Fator do 6.1 | LF da PRT (5008: `LF-GSV-5008-26_r2.xlsx` item 1.2 = 1,3925); sem LF = regra do contrato 1,25 × 1,4325 = 1,790625 |
| Lista de materiais do projeto (largura útil de telha etc.) | `PRT_xxxx\…\MD E PROJETO\…\LM-*.xlsx` |
| Saída | `PRT_xxxx\PROPOSTA\NFS\NF-RM-<rom>-<PRT>.xlsx` (o app lê com `ferramentas\nfs_material.py`) |

## Regras de preço

1. **Item que existe na PQ:** preço da PQ na unidade da PQ, mesmo abaixo do custo.
2. **Item da PQ que não está na PRT aprovada:** fatura no próprio item da PQ e entra na revisão da PRT. **Nunca no
   6.1** (Maraísa).
3. **Sem item na PQ:** 6.1 = custo da NF de compra (com IPI) × **fator fixo**: o da LF da PRT, ou, sem LF, o do contrato
   1,25 × 1,4325 = 1,790625. Maraísa (08/12) testou "25% + impostos da compra por item" e mandou voltar: "faça pelo
   fator fixo que estava sendo usado". Item de 6.1 exige mapa de cotação ou acordo do gestor para orçamento único: pedir
   ao Douglas no e-mail, com itens e valor.
4. **Item da PQ em kg (3.2.2.83/84, 3.1.2.15, 2.23.x):** peso na aba Memória de Peso.
   - Se a NF de compra traz o peso líquido, usar esse peso, repartido pelo peso desenhado.
   - Senão, peso teórico desenhado: porca pela ASME B18.2.2, arruela pela B18.22.1/F436, furo no Ø primitivo; volume
     × densidade. Ele sai ≈ 6% acima do real.
5. **Conversões:**
   - telha: m linear × largura útil (LM) = m²;
   - perfilado de 6 m = 2 peças de 3 m;
   - CT = cento.
6. **Romaneio sem código, mas com item equivalente na PRT:** usar o item da PRT (perguntar se houver dúvida).

## Tipo de NF (o que o Wagner emitiu até 17/11)

| Material | Natureza da operação | CFOP / CST |
|---|---|---|
| Comprado de fornecedor (item da PQ ou 6.1) | Outra saída não especificada | 5949 / 041 |
| Fabricado pela GSV | Venda de produção | 5101 / 000 |

**Passou por qualquer fabricação da GSV = NF de venda 5101** (Maraísa 23/11), mesmo barra comprada e só cortada ou
pintada: cantoneira, barra, chapa, viga, proteção NR-12. Nesse material vale o peso do romaneio (Mateus), em t, no item
2.x da PQ, com a descrição da PQ. Precedentes: 5104, 5106, 5107, 5108, 5114, 5115, 5116.

O `gerar_nfrm.py` já grava 5949/6949 na aba Premissas; o modelo do André dizia 5102, que estava desatualizado. Todos
os itens do romaneio vão na mesma NF, inclusive os de 6.1; só o material fabricado sai em NF separada. O Wagner copia
da aba Faturamento a descrição, o NCM, a UN, a Qtde e o preço un. de venda. Os impostos saem zerados e as informações
complementares levam "PRT_xxxx - título". E-mail ao Wagner: só o que ele precisa para emitir (romaneio, PRT, valor,
tipo de nota), sem PQ, peso ou 6.1. Natália em cópia.

**Reforma Tributária (CBS/IBS):** ler `referencias/reforma_tributaria.md`. Resumo:

- Em 2026 é teste (CBS 0,9%, IBS 0,1%) e não muda o preço da planilha. CST/cClassTrib provável: 000/000001.
- Em 2027 PIS/COFINS acabam: o fator do 6.1 e a aba Premissas precisam ser revistos antes da primeira NF.
- Tabelas oficiais da Receita: `python scripts/rtc_tabelas.py` (`atualizar` uma vez; depois `ncm`, `classtrib`,
  `aliquotas` e `grupo2026`).

## Passo a passo

1. Ler o e-mail, baixar as DANFEs (`anexos UID pasta`), copiar o romaneio.
2. Extrair os itens das DANFEs (pdfplumber; `scripts/danfe_ajel.py` é um exemplo de parser). A soma tem que fechar com
   o total da nota, IPI incluído.
3. Montar o mapa: item do romaneio × linha da NF × item da PQ × preço × PRT aprovada. Levar as dúvidas à Maraísa ou ao
   João em questionário com o valor de cada opção.
   - **Conferir a LF da PRT ANTES de montar o mapa, item por item (regra da Maraísa, 28/11)**, inclusive os que já têm
     item da PQ no romaneio e os industrializados:
     - procurar cada item do romaneio na LF; se estiver, o preço e o fator saem da LF (6.1), como na 5118;
     - abrir todo `LF*` da pasta PROPOSTA pelo conteúdo, não pelo nome (na 5055, o `LF-GSV-5053-26.xlsx` é a LF-5055);
     - LF em `DESATUALIZADO` ou de outra PRT não vale;
     - sem LF na PRT aprovada (nem 6.1), registrar "sem LF" na resposta; 6.1 sem LF = fator do contrato 1,790625.
     - Na resposta à Maraísa, dizer o que a conferência da LF achou.
   - **Conferir o NCM de cada item** antes de gerar (o Wagner copia o NCM da aba Faturamento para a NF):
     - o capítulo bate com o material da descrição (39 plástico, 73 obra de aço, 72 aço bruto, 74 cobre, 76 alumínio,
       84 máquina, 85 elétrico);
     - itens parecidos da mesma nota têm NCM parecido (abraçadeira de aço = 7326, não 3926);
     - o mesmo produto em NF anterior teve o mesmo NCM.
   - NCM suspeito: questionário com o código da DANFE e o sugerido. Corrigir só na aba Faturamento (célula com
     comentário); a aba NF Compra fica igual à DANFE. Se a planilha já foi ao Wagner, avisar ele.
4. Escrever o spec JSON (exemplos em `exemplos/spec5112.py` e `exemplos/specs.py`; trocar os caminhos `AQ`) e gerar:
   `python scripts/gerar_nfrm.py spec.json saida.xlsx`. O modelo é a 5102 do André; ele estende as faixas e
   acrescenta as abas "Romaneio" e "Memória de Peso".
   - **Material fabricado (sem DANFE, NF 5101):** `python scripts/gerar_nfrm_ind.py spec.json saida.xlsx`. O modelo é a
     5108 do André. A Qtde de cada Ref. é a soma da aba Romaneio ÷ 1000, com 4 casas; o preço é o da PQ direto. Spec de
     exemplo: `exemplos/specs_2311.py`. Depois do recálculo no Excel, conferir com
     `python scripts/conferir_ind.py saida.xlsx total_esperado` (o `recalc_conferir` quebra nas linhas vazias).
5. `python scripts/recalc_conferir.py saida.xlsx` recalcula no Excel e confere:
   - dif. NF compra = 0;
   - conferência do Resumo = 0;
   - sem `#erro`;
   - total por item.
6. Testar a leitura do app: `nfs_material.ler` + `proposta`. Item fora do painel cai em "6.1 por valor"; isso é aviso,
   não erro.
7. Copiar para a pasta NFS. Se já houver arquivo com o mesmo nome, olhar antes e guardar como `.bak-<data>`.
8. Rascunho de resposta na mesma conversa: `scripts/responder.py UID corpo.txt para cc anexo`.
   - Para: Wagner.
   - Cc: Douglas, Mateus, Natália, André, Alexandre, Elizeu, Gabriel, Luiz Carlos, Matheus Silva, Vitor Hugo.
   - Corpo com @menções:
     - Wagner: total e itens;
     - André: o que sai da PRT e precisa de revisão;
     - Douglas: o 6.1.
   - **Nunca enviar**: quem envia é ela ou ele.
9. Desenho das peças em kg, se pedirem: `scripts/dwg_memoria.py` gera o script do AutoCAD. Rodar o
   `accoreconsole.exe` **pelo PowerShell** (`Start-Process … -Wait`): pelo bash ele trava. O script de saída precisa
   ter quebra de linha CRLF.

## Pegadinhas

- **Romaneio `.xls` lido pelo `xls_txt.py`:** a coluna DESCRIÇÃO é o campo 13 (o 12 é "dimensões", que vem "-").
  Casar romaneio × NF pela descrição **e** pela quantidade. Assertar que a descrição não está vazia; quantidade
  sozinha casa errado.
- **NCM errado na DANFE do fornecedor:** conferir se o capítulo bate com o material (39 = plástico, 73 = aço, 85 =
  elétrico) e comparar com itens parecidos da mesma nota. Exemplo: a AJEL pôs 39269090 numa abraçadeira U de aço; o certo
  é 73269090. Corrigir na aba Faturamento e deixar a aba NF Compra como na DANFE.
- **Descrição na NF:** usar a do romaneio, que é a do fornecedor sem a marca. Na DANFE a marca vem colada à descrição.
- **Linha embaralhada no texto da DANFE** (dígitos intercalados com letras): decodificar e conferir com uma NF anterior
  do mesmo produto, sem chutar. Exemplo: a bucha plástica S6 tem NCM 39259090.
- **E-mail sem anexo** (ex.: 5099): pedir a DANFE ao Mateus em rascunho. Não montar a planilha com preço inventado.
- **E-mail só com orçamento/OC, sem DANFE** (ex.: 5113): procurar no Gmail a aprovação da Anglo para a compra
  (`buscar` pelo nº do orçamento). Isso vale como mapa de cotação do 6.1 e é citado no e-mail. Montar a planilha com o
  custo do orçamento, pedir a DANFE ao Mateus e só liberar o rascunho do Wagner depois de conferir a DANFE.
- **Quantidade da DANFE ≠ romaneio** (5113: romaneio 37, NF 36): faturar pela NF de compra (Maraísa 18/11) e pedir ao
  Mateus no e-mail para corrigir o romaneio. Sempre comparar a quantidade de cada item, não só o total. Anexar a DANFE
  ao rascunho do Wagner.
- **Thread na lixeira** do Gmail: ler de `"[Gmail]/Lixeira"` só para responder; não restaurar.
- **Planilha já existente na pasta NFS** pode ser cópia de outra (a 5105 era cópia idêntica da 5102): comparar o hash.
- **Preço da PQ por kg:** dá de 4 a 19 vezes o custo em porca e estojo. Está correto pelo contrato, mas avise: pode
  travar na revisão da PRT.
- **DANFE de compra com CBS/IBS** (2026): é destaque de teste. Não entra no custo do 6.1 nem na soma que fecha com o
  total da nota.
- **O Omie emite a quantidade com 4 casas.** A NF 5066 arredondou kg para 2 casas e saiu R$ 2,50 abaixo. Na planilha,
  Qtde = ROUND(…, 4) e linha = ROUND(qtd × preço, 2). No modelo do André, o preço do industrializado é
  ROUND(PQ ÷ 1,2825, 2) × 1,2825, que dá 34.840,07 no 2.11.1 (PQ 34.840,08); o `gerar_nfrm_ind.py` corrige isso.
- **Romaneio PRT_5042 com material de NR-12** (cantoneira, chapa, proteção): fatura na **PRT_5043** (materiais para
  NRs), como a 5106 e a 5116. A NF sai com "PRT_5043 - FORNECIMENTO DE MATERIAIS PARA NRS" e o Mateus corrige o
  romaneio. O `nfs_material` do app só procura pastas `PRT_*`; as "PRT-5042-…/PRT-5043-…" ficam de fora.
- **Condulete "S/TP" + tampa cega comprada à parte** (5117): o item da PQ é "condulete COM tampa", então a tampa já está no
  preço. Decisão da Maraísa (23/11): a tampa vai junto do condulete, sem linha própria.
  - No spec da tampa: `fat: false`, `incluso_em: [refs dos conduletes]` e preço 0.
  - No condulete: `custo_mais: [ref da tampa]` e `desc_fat: "... COM TAMPA CEGA"`.
  - A Conferência Saldos fecha a tampa pela soma dos conduletes. Exemplo: `exemplos/spec5117.py`.
- **NCM errado só na NF de venda:** `ncm_fat: [ncm, comentário]` no spec grava o NCM certo na aba Faturamento, com
  comentário na célula.
  - Na 5117 a AJEL pôs 72142000 (vergalhão) no borne sindal; corrigido para 85369090.
  - NCMs da AJEL que se repetem e já foram aceitos: arruela e bucha de alumínio 79070010, zamak 74122000, grampo U
    73089010.
- **O peso líquido da DANFE da AJEL não serve:** 1,77 kg numa nota de 55 kg brutos. Itens em kg vão por peso teórico
  (Memória de Peso) ou por pesagem.
- **Código do romaneio × PRT aprovada:** se a PRT aprovada já prevê o material em outro item da PQ, com quantidade
  compatível, pergunte.
  - Na 5117, o romaneio pôs o parafuso 3/8" e a arruela no 3.2.2.84; foram para o 2.23.1 da R.0 (R$ 148,80/kg, em vez de
    R$ 745,64/kg).
  - Confira também o código que a PRT deu ao material da LM: a R.0 da 5055 pôs os grampos U de 1" no 3.2.1.107, que é o
    de 1/2".
- **PRT nova sem pasta NFS** (5055): criar `PROPOSTA\NFS`.
  - O app não vê pasta com hífen ("PRT-5055-…") nem PRT fora do painel (`dados.json`).
  - Para testar, rodar `proposta()` com a PQ do `pq_contrato.json`.
- **O gerador arredonda o valor de cada linha a 2 casas** (S e T da aba Faturamento), como a NF.
- **A medição trava se a PRT aprovada não tiver o item ou a quantidade.** Conferir sempre na pasta do BM: em 17/11, a
  5008 válida era a R.3, sem o bloco de materiais elétricos da r4.
- **PRT aprovada só com 6.1 itemizado na LF** (5054, 25/11): o fator do 6.1 é o que está embutido nos preços da LF.
  Divida o preço da LF pelo custo cotado: na 5054 dá 1,6875 em todas as linhas. Não use o 1,790625. Regra da Maraísa:
  se todos os itens estão na LF, com quantidade dentro, fica tudo no 6.1, mesmo havendo item na PQ. Anote na Obs a
  linha que passar do valor da linha da LF. Exemplo: `exemplos/spec5118.py`.
