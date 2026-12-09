# Reforma Tributária (CBS/IBS) na NF de material

Fonte: repositórios abertos da Receita Federal (17/11/2026), lidos e conferidos:

- `calculadora-rtc-regime-regular`: a que vale para a GSV (regime regular). As tabelas oficiais (CST, cClassTrib,
  NCM, alíquotas) ficam nas migrações SQL. `scripts/rtc_tabelas.py` gera um SQLite local a partir delas; não precisa
  subir a API Java.
- `calculadora-rtc-simples-nacional`: só interessa quando o **fornecedor** é do Simples (crédito de CBS/IBS na compra,
  a partir de 2027).
- `calculadora-rtc-gerador-danfse`: gera o PDF da DANFSe a partir do XML da NFS-e nacional. Serve para NF de
  **serviço** (BM), não para esta skill.

## 2026: ano de teste

| Tributo | Alíquota | Ente |
|---|---|---|
| CBS | 0,9% | União |
| IBS UF | 0,1% | Estado |
| IBS Mun | 0% | Município |

Base de cálculo da NF-e em 2026:

- soma: vProd, vFrete, vSeg, vOutro;
- subtrai: vDesc, vPIS, vCOFINS, vICMS (e FCP).

Exemplo: `python rtc_tabelas.py grupo2026 1000 0 0 0 16.5 76 190` → base 717,50; CBS 6,46; IBS UF 0,72.

**Preço da planilha NF-RM não muda em 2026.** O valor continua fiel à PQ (ou ao 6.1). O destaque de CBS/IBS é
do emissor: Wagner com a contabilidade.

## Classificação provável das nossas NFs

| Operação | ICMS (hoje) | IBS/CBS provável |
|---|---|---|
| Material comprado e faturado à Anglo (PQ ou 6.1) | 5949 / 041 | CST 000 / cClassTrib 000001 (tributação integral) |
| Fabricado pela GSV | 5101 / 000 | CST 000 / cClassTrib 000001 |

- NCMs de aço que usamos (7308 estrutura, 7318 parafuso/porca/arruela) não têm tratamento especial no banco.
  Conferir outro NCM com `python rtc_tabelas.py ncm <ncm>`.
- **Não usar** 410029 ("operações acobertadas somente pelo ICMS") nem 410999 ("não onerosas"). O fornecimento à
  Anglo é oneroso.
- A coluna da direita é leitura das tabelas, não parecer fiscal. Se o Wagner usar outro código, perguntar o porquê e
  registrar aqui. Nunca corrigir a NF por conta própria.

## DANFE de compra com CBS/IBS

O passo 2 da skill confere a soma dos itens com o total da nota, IPI incluído. Em 2026, a DANFE do fornecedor pode
trazer colunas ou quadro de CBS/IBS.

- Isso é destaque de teste: **não somar** no custo do 6.1 nem na conferência do total.
- Se a soma não fechar, olhar se o total da nota (vNF) incluiu CBS/IBS antes de mexer no parser.

## 2027: muda o preço do 6.1

- PIS e COFINS acabam em 2027 (a calculadora já os tira da base a partir de 2027). A CBS entra com alíquota cheia.
  A partir de 2027 a alíquota não está mais no banco: tem que ser informada.
- Ficam desatualizados:
  - a aba **Premissas** do modelo do André: o gross-up do 6.1 usa PIS 1,65% + COFINS 7,6% + ICMS 19%;
  - o fator da LF (5008: 1,3925; regra 1,790625; contrato 4921 ×1,85 com PIS/COFINS dentro).
- **Antes da primeira NF-RM de 2027:** avisar o João e a Maraísa para revisar o fator com o Wagner e a contabilidade.
  Não trocar PIS/COFINS por CBS sozinho: depende de crédito, alíquota do ano e do que o contrato permitir repassar.
