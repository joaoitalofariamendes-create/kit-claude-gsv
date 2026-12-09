# Revisões de 26/10/2026: 5019, 5042, 5043 e 5026 (inclusão, correção de preço, tendência e encerramento)

O caso a seguir é de um pedido da Maraísa, feito sem questionário porque ela estaria ausente. As decisões foram
registradas como premissas. O Codex reprovou a v1 e aprovou a v2.

## Onde está

**Pasta:** `Trabalho\_sistema\revisao_PRTs_2610\`. Entregas na Área de Trabalho dela, em `Revisões PRT 26-10-2026`.

**Scripts, na ordem:**
1. `fontes.py`, que lê o painel, a PQ e o formulário;
2. `necessidade_5042.py`, que grava um JSON quando é rodado direto;
3. `plano.py` → `plano.json`;
4. `gerar_rev.py <PRT…>`, para o modelo novo (inclusão de linhas e correção de K);
5. `gerar_5026.py`, que passa uma PRT do modelo antigo para o novo usando outra PRT como molde;
6. `conferir.py`;
7. `quadro.py` e depois `recalc_quadros.py`.

**Revisões do Codex:** `_v1\` e `_v2\` guardam a tarefa, o manifesto e o relatório de cada rodada.

## Quatro tipos de revisão e como cada um foi feito

**Inclusão pura (5043):**
- só a linha pedida, com o executado;
- o total sobe e o resto fica intacto.

**Correção de preço + inclusões (5019):**
- a HE digitada com valor errado passa à fórmula `=K_pai*(1+PQ!$F$39)`, a mesma do turno noite da própria PRT;
  HE 100% usa `F38`, noturno `F40`;
- o quadro distingue "preço corrigido" (diferença > 0,5%) de "sem arredondamento";
- as inclusões entram pelo executado, sem projeção, quando a usuária disser que não há histórico;
- a etapa de cada inclusão vem do bloco do RDO.

**Tendência com total mantido (5042):**
- necessidade conservadora até a data-fim:
  - HN e equipamentos: maior ritmo entre o ciclo (desde o 1º uso) e a última semana;
  - HE 75%: maior semana × semanas restantes;
  - mensais: mês atual × meses restantes;
  - mobilização: executado ÷ 0,7;
- doadoras: HE 75% das funções ativas + a função com sobra clara, cortadas na proporção da sobra;
- nenhuma doadora fica abaixo da necessidade;
- HE 100%, itens sem uso e fornecimentos que não estouraram ficam como estão.

**Encerramento com total mantido (5026):**
- todas as linhas = executado;
- a etapa sem execução vai a zero;
- o saldo que o valor mantido exige fica na verba 6.1 (1 vb, `K = executado + saldo`, composição visível na fórmula);
- o executado por etapa vem das Medições da pasta PROPOSTA e dos blocos de RDO.

**Ajuste numa revisão ainda não emitida (27/10, 5019 e 5042):**
- O número da revisão não muda e o arquivo é regerado pelo plano. A data passa a ser a do dia, e a versão anterior
  fica guardada em `_vN`.
- **Hora improdutiva de equipamento** ("60% produtiva e 40% improdutiva"):
  - antes de dividir, confira na PQ que a x.2 tem o mesmo preço da x.1. Com o mesmo preço, o valor não muda;
  - a linha x.2 entra logo abaixo da x.1, copiada dela;
  - a divisão vale sobre as horas que já estão na revisão (`plano.dividir_gerador`).

## Armadilhas técnicas

- **Tarifas múltiplas de 0,0099.** As tarifas de HN da PQ são múltiplas de R$ 0,0099 e as de HE 75% de
  R$ 0,017325. Fechar só com linhas de HE para em resíduo ≈ R$ 0,0047. Pôr uma linha HN entre as variáveis dá passo
  de R$ 0,002475 e resíduo abaixo de R$ 0,0025.
- **Duas linhas na mesma chave da Base.** Duas funções cobradas no mesmo item (Chaparia + TIG como MIG) viram duas
  linhas. O painel lia com `=` e perdia 182 h; `acompanhamento_prts.base_ate` agora soma.
  - Ao usar série do painel, conferir incremento diário negativo: é sinal de leitura errada, não de consumo.
- **Código gravado pelo COM:**
  - "3.1" sem apóstrofo vira o número 3,1 e o PROCV devolve 0;
  - códigos sem ponto ("4", "6") são número na PQ;
  - conferir no PDF que nenhuma descrição saiu "0".
- **`NumberFormat` em Excel pt-BR** gravou "#.##000##". Use `NumberFormatLocal = "#.##0,00##"`. Célula "Geral" já
  mostra as casas.
- **Inserir no fim do bloco** não entra na SOMA do subtotal. Reescreva `=SUM(L<início>:L<subtotal-1>)`.
- **Quebras de página.** O Excel oculto não informa as quebras automáticas (`HPageBreaks` só lista as manuais).
  Exporte o PDF; se a última página não tiver "APROVAÇÕES", ponha a quebra antes de "Observações" e exporte de novo.
- **Linhas do controle de revisões.** As linhas vazias 12–13 do modelo vêm sem moeda e sem data. Para acrescentar
  uma linha, copie a linha inteira (`Rows(13).Copy` + `Rows(14).Insert`) e copie os formatos de J/L da linha 11.
  Colar formato numa faixa de várias linhas desfaz a mescla D:I.
- **Texto histórico do controle:** copie literal da revisão anterior, com grafia e espaços.
- **Nunca `import gerar` com a pasta da simulação da 5007 no `sys.path`.** O `gerar.py` de lá não tem
  `if __name__` e regrava a simulação.
- **Codex no Windows:** os sandboxes `read-only` e `workspace-write` falham ("helper_unknown_error"). Use
  `danger-full-access` com a tarefa só de leitura, o manifesto SHA-256 (sem incluir o próprio manifesto) e a janela
  visível.
