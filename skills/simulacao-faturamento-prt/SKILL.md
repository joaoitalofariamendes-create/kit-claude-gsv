---
name: simulacao-faturamento-prt
description: Simula o faturamento de uma PRT do contrato 4600034921 (GSV × AABA) até uma data (ex. "até 31/12"), só mão de obra ou a PRT inteira, pela tendência recente do painel de PRTs (últimos 5 dias úteis); e monta planilha de meta de faturamento por PRT/mês. Use quando pedirem "simulação/projeção de faturamento da PRT xxxx até dd/mm", "quanto a PRT fatura até o fim do mês/ano", "meta de faturamento por PRT" ou "separa a meta por mês". Não grava produção, não gera BM.
---

# Simulação de faturamento de PRT

Só leitura. Saída = .xlsx na Área de Trabalho (`C:\Users\GSV\Desktop`), nunca em `BMs\`.

## Fonte
`Trabalho\_sistema\gerador_bm_acumulado\acompanhamento\dados.json` (painel De6MdYxQ; conferir `bm`, `ciclo`, `ultimo`,
`gerado`). Se a produção ainda estiver no BM anterior, usar a cópia isolada mais nova do painel (PASSAGEM diz onde).
Campos por item: `realizado_q` = medido ATÉ O BM ANTERIOR (NÃO inclui o ciclo); `ciclo_q` = feito no ciclo;
saldo hoje = contratado − realizado_q − ciclo_q. (Erro já cometido em 13/11: tratar realizado_q como se incluísse o ciclo.)

## Regras (as mesmas do `acompanhamento_prts.py`)
- Horas (HH, HM, HE 75% 1.5.2): tendência = `ritmo_q` do painel (ritmo dos últimos 5 dias úteis lançados,
  `acompanhamento_prts.JANELA_TENDENCIA`) × dias úteis restantes. Não usar a média do ciclo inteiro (João, 02/12/2026:
  "você precisa colocar a tendência com informações recentes, se não todas as nossas previsões vão sair muito erradas").
  `dados.json` antigo sem `ritmo_q`: ciclo_q ÷ dias úteis decorridos. Dias úteis = seg–sex fora de
  `guia_medições\regras_horas.FERIADOS` (14/11 municipal de Barro Alto, 20/11, 25/12...).
- HE 100% (1.5.1), mobilização (1.6), fornecimento de material (2.x/3.x), 6.x: sem projeção.
- Mensal (micro-ônibus, manutenção tenda/container, andaime m/mês): repete o ciclo (ou o mês anterior se zero);
  pedaço do mês seguinte = dias/31.
- Veículo por dia (caminhonete 5.1.18.1): dias corridos ÷ 31.
- Não cortar pelo saldo: mostrar "acima do contratado" à parte (já incluso no total).
- MO = funções 4.x + HE 1.5.x logo abaixo de cada função.
- Conferência obrigatória: feito do ciclo da simulação = `ciclo` da PRT no painel (o script faz assert). O total do ciclo
  deve bater com `proj` do painel (diferença só da caminhonete por dias corridos).

## Script
`Trabalho\_sistema\estudos\simulacao_faturamento\simular_faturamento_prt.py <dados.json> <saida.xlsx> <PRT> <aaaa-mm-dd>`
(abas Resumo por grupo + Itens). Rótulos de texto ainda citam BM 5033/31-12: ajustar ao usar outro período.
`meta_faturamento_xlsx.py` = modelo da planilha de meta (tabela + gráfico de barras). Para editar planilha que a
usuária já mexeu, usar Excel COM (openpyxl apaga gráficos ao salvar), backup antes, `NumberFormatLocal` pt-BR.

## Meta por mês (16/11)
Planilha `Desktop\Meta de faturamento PRTs - dezembro 2026.xlsx`, aba "Meta por mês" com fórmula ligada à aba
"Meta dezembro". Novembro = ciclo BM (06–05). Regras dela: 5042 = previsão do BM no painel, resto em dezembro;
5043 60/40; 5063 medido agora e ART (6.3) em dezembro; demais tudo em dezembro.
