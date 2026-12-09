# Simulação da 5007 (24/10/2026): método por apontamentos e etapas

Caso de referência: a simulação v4.1 de revisão da PRT 5007, feita a pedido da Maraísa em 24/10/2026. O Codex
(GPT-6-Astra, esforço médio) a aprovou com ressalvas depois de cinco rodadas de revisão.

**Onde está:**
- pasta: `Trabalho\_sistema\simulacao_revisao_PRT_5007_2410\`;
- scripts, na ordem: `analisar.py` → `plano.py` → `gerar.py` → `quadro.py`;
- `alocacao_etapas.py` e `tendencia_etapas.py`;
- histórico: memória `simulacao-revisao-5007-2410`.

Para outra PRT, partir desses scripts, mas conferir antes o layout da planilha, as abas do RDO e as decisões.

## 1. Premissas da usuária (5007)

- **Base e prazo:** R.2 aprovada (M231 = R$ 3.959.840,83), total mantido, obra até 10/12, efetivo atual sem mudança
  brusca.
- **Método:** "revisão de proposta é uma análise de apontamentos, não de campo".
- **Frentes incertas:** tubulação, teste hidrostático e infraestrutura/painéis. "Não vamos mexer nesses itens, muito
  incerto": nenhuma redução nelas. Aumento de executado mais efetivo atual na linha onde a função trabalha não conta
  como mexer.
- **Itens que saem:** Ajudante de Elétrica e gerador 50 kVA, com as mobilizações do gerador.
- **Turno da noite:** "não haverá mais"; o noturno futuro é zero.
- **Mobilizações:** "não tem mobilização não medida". Unidades = medido ÷ 0,7, arredondado para cima. A desmobilização
  completa os 0,3. Sem novas mobilizações; um container só.
- **Andaime 5.2.7:** é cobrado por montagem. Fica só o executado (+908 m), sem montagem futura.
- **Linha 207, Encarregado de Andaimes da elétrica:** M = F × L ignorava K = 440 h. Por decisão dela, a fórmula foi
  corrigida e as 440 h mantidas.

## 2. Necessidade por função (`analisar.py`)

- **Executado:** o do Painel, isto é, o Acumulado do BM anterior mais o ciclo até a posição.
- **HN:** ritmo dos últimos dias úteis com o efetivo atual (19–21/10).
- **HE75:** janela maior (13–21/10), porque é irregular.
- **Dia atípico:** o 22/10 (5 pessoas remanejadas para outro RDO e 4 ausências) fica fora do ritmo e dentro do
  executado.
- **Necessidade** = executado + ritmo × dias úteis até a data-fim (33). Ciclo inteiro e janela com o dia atípico
  entram só como colunas de sensibilidade.
- **HE100:** só o executado. **Noturno:** só o executado, depois que o turno acabou.
- **Itens mensais:** executado mais os meses restantes. O mês parcial de dezembro depende da regra de faturamento,
  que segue pendente.
- **Equipamentos:** a mobilização acompanha o equipamento. Equipamento citado em RDO recente não é doador, mesmo sem
  hora-máquina medida (o Munck foi usado em 22/10).

## 3. Executado por etapa (`alocacao_etapas.py`)

Os Apontamentos não trazem a etapa (a coluna FASE está vazia). O RDO mostra quem trabalhou em cada bloco da PRT e o
que foi feito.

1. **Aba certa:** ler só a aba da frente da PRT, que na 5007 é `RDO - PERFURATRIZ`. A aba `RDO - FL.02 WELLIGTON`
   repetia "desmobilização" todo dia e contaminou a v3.
2. **Bloco:**
   - o cabeçalho é a linha com o número da PRT;
   - as pessoas estão nas colunas B (nome), G (cargo) e K (horas);
   - as atividades ficam entre "COMENTÁRIOS CONTRATADA" e "COMENTÁRIOS FISCALIZAÇÃO".

   Ler um arquivo por número de RDO. Bloco de conteúdo igual conta uma vez (o 5198 repete o 5101). Se a data faltar nos
   Apontamentos, usar a do RDO.
3. **Função da pessoa:** vem dos Apontamentos da mesma pessoa, no mesmo dia, na PRT, e não do cargo do RDO. O RDO
   escrevia "MONTADOR INDUSTRIAL" para operador de PTA; com isso saíram 425 h do Mecânico.
   - Nomes: tratar abreviações (JR = JUNIOR) e aceitar raiz de 5 letras ou Levenshtein ≤ 1 (≤ 2 em nomes de 7 letras
     ou mais).
   - Apontada em outra PRT no dia: fora.
   - Com duas funções no dia: fora e listada, nunca decidida pela ordem alfabética.
   - Sem apontamento em lugar nenhum: fica com o cargo do RDO.
4. **Horas por atividade:** as horas da pessoa são divididas igualmente entre as atividades do bloco. É uma
   aproximação, declarada no relatório.
   - A etapa citada pelo nome prevalece, nesta ordem: SKID, SALA HIDR, TESTE, TUBULAÇÃO, INFRA, MOB.
   - Só depois valem as palavras genéricas da etapa ("linha de vida", "steel deck", "reservatório de óleo").
   - Saem as linhas "Obs:", "Observação" e "SEM ATIVIDADE", porque podem ser retroativas (RDO 5374 A49).
5. **Atividade não identificada:** no cenário principal, é rateada como as identificadas. O pior caso põe toda a não
   identificada (histórico e período atual) na linha mais sensível, sem contar duas vezes. É sensibilidade declarada,
   não critério.
6. **Aplicação:** as participações valem sobre o executado oficial do Painel. Antes, conciliar as horas RDO × Painel
   por função: Mecânico 1.943 × 2.308 h, Ajudante 470 × 439 h, Pintor 318 × 306 h.
7. **Futuro por etapa** = necessidade futura × participação no período atual (último mês).
8. **Mínimo da linha doadora** = executado estimado na etapa + futuro estimado, arredondado para cima. Os mínimos da
   HE e do noturno saem das participações da função pai.

## 4. Etapas concluídas (`tendencia_etapas.py`)

Usar a última citação da etapa nos RDOs:
- skid 01: 26/05;
- skid 02: liberado em 08–09/07;
- mobilização e canteiro: abril e maio.

As linhas dessas etapas descem até o executado estimado, sem zerar. Função sem horas há meses fica com o executado
(Topógrafo: 193,6 → 61 h). Item pontual sem nada executado, numa etapa concluída, pode doar (estrutura 2.2.2, 0,38 t);
precisou de um ajuste no script, porque a proteção padrão dos pontuais mantinha o contrato.

## 5. Plano (`plano.py`)

**Grupos de redução:**
- decididas pela usuária;
- por apontamentos (etapas concluídas, sem uso);
- fechamento acima do mínimo numa etapa ativa, fora das frentes incertas (na 5007, a sala hidráulica).

**Fechamento exato:**
- as tarifas de Mecânico, Ajudante e Pintor são múltiplas de 0,0099, então a HE75 e o noturno (tarifa com 6 casas)
  entram como variáveis;
- escolher a HE e o noturno para que o resíduo mod 9.900 fique pequeno e depois resolver as horas inteiras;
- |resíduo| < R$ 0,0025;
- critério: o menor corte;
- nenhuma hora acrescentada só para fechar.

Antes de gerar, conferir que nenhuma linha doadora fica abaixo do mínimo.

## 6. Planilha (`gerar.py`, legado `PRT_Aprov`)

**Layout da R.2 da 5007:**
- C = código, D = marcador de revisão, E = unidade, F = efetivo/quantidade, K = horas por pessoa, L = preço, M = valor;
- linhas de função: M = F × K × L;
- HE, noturno, andaime, gerador e mobilizações: M = F × L.

**Edição:**
- trabalhar em cópia no `%TEMP%`, pelo COM, e ler com `.Value2`;
- K só muda com F quando K repetia a quantidade;
- K16 fica congelado;
- células alteradas em laranja RGB(248,203,173);
- coluna D e amarelo da R.2 intactos;
- motivo de cada linha na coluna Y;
- linha 17 "SIM" no controle ("SIMULAÇÃO … NÃO EMITIR");
- container mostrado como 1 × 8.

**Impressora padrão inacessível** (IMP-GSV-AABA): o Excel oculto trava em "Configurar impressora" e o PDF falha com
"A impressora atual não está disponível". A solução fica no próprio script:
- uma thread clica em Cancelar nas janelas com "impressora" no título;
- o `ActivePrinter` da sessão vira "Microsoft Print to PDF em NeXX:" só durante a exportação;
- não alterar a impressora padrão do Windows nem o `comum.py`.

**Conferências:**
- linhas alteradas = plano;
- nenhum preço mudou;
- sem valores negativos;
- soma dos deltas = delta do total;
- total conferido em centavos e na precisão integral.

## 7. Revisão pelo Codex

**Tarefa** (`TAREFA_CODEX_REVISAO.md`):
- "Decisões já tomadas (não são erro)" no topo, com a fala da usuária e o motivo;
- só leitura: o Codex grava apenas `REVISAO_CODEX.md` e não roda `gerar.py`; para reproduzir, copia a pasta para o
  `%TEMP%`;
- manifesto SHA-256 antes e depois;
- cada versão e a sua revisão vão para `_vN\`.

**Lançamento neste PC:** `rodar_codex.ps1`, em janela visível, com aprovação manual da usuária:

```
codex exec -m gpt-6-astra -c model_reasoning_effort="medium" -s danger-full-access
```

O sandbox `workspace-write` falha no Windows ("helper_unknown_error"). Se a conta bater o limite de uso, relançar
depois do horário que a mensagem indica.

**Achados dele nesta simulação** (servem de checklist):
- andaime projetado como mensal;
- corte por rateio em frente incerta;
- hora acrescentada só para fechar;
- máximo entre cenários misturando fases;
- RDO de outra aba contaminando a tendência;
- operador de PTA contado como Mecânico;
- palavra genérica vencendo a etapa explícita;
- pior caso contando duas vezes;
- JSON com campos velhos;
- RDO duplicado;
- nome abreviado;
- caso ambíguo decidido pela ordem alfabética;
- referências de versão erradas.

Se a revisão muda só a análise, conferir se as quantidades já cobrem os novos mínimos antes de regerar a planilha. A
v4.1 cobriu, e nada foi regerado.

## 8. Da análise à revisão para o gestor (`emitir_r4.py`)

Na mesma tarde, a v4.1 virou a rev. 4 de verdade, para o gestor da Maraísa validar:
- `PROPOSTA\REVISADA\PRT-GSV-DOP-B-2026-5007_r4.xlsx` e `.pdf`;
- `Analise Comparativa de PRT_5007 rev 2 x rev 4.xlsx`.

**Molde:** o rascunho da rev. 4 que o André começou em `PROPOSTA\PRT-GSV-DOP-B-2026-5007.xlsx`, uma cópia da r03 no
`Formuário_PRT`. O rascunho é copiado para o `%TEMP%` e o original fica intacto (conferido por hash).

**Layout do Formuário_PRT:**
- C = código, D = descrição, I = unidade, J = quantidade (fórmula como `=4*44*15`);
- K = preço pela `PROCV(PQ,6)`; HE: K = K_pai × fator + K_pai; noturno: K = K_pai × 0,2;
- L = J × K; total em L244 ("Custo Total da PRT");
- controle de revisões nas linhas 9–13: C revisão, D texto, J valor, K solicitante, L data; data da PRT em J6.

**Passos:**
1. Casar as linhas da R.2 com as do formulário na ordem e exigir preço igual em todas.
2. O rascunho tinha as quantidades da **r03**, então todas as linhas recebem a quantidade final, não só as que a v4.1
   alterou.
3. As linhas que só a r03 tinha e sem executado no painel (Topógrafo HE, Inspetor de Ultrassom, Eletricista noturno)
   ficam zeradas.
4. Gravar J nas 59 linhas e marcar J e L em amarelo.
5. Congelar J12 (o valor da rev. 3, que era `=L244`).
6. Linha 13: número 4, descrição curta (a longa saiu cortada no PDF), J13 = `=L244`, solicitante igual ao da rev.
   anterior, data 24/10/2026.
7. Apagar o nome `SIM` e as configurações de simulação do @RISK.
8. Salvar no `%TEMP%`, exportar o PDF pela `Microsoft Print to PDF` e copiar para a REVISADA.

**Conferências:**
- L244 igual ao integral da análise;
- L = J × K em toda linha alterada;
- diff contra o rascunho: só J6, as 59 células J, J12 e a linha 13;
- nenhuma palavra proibida nas partes XML e no texto do PDF;
- PDF olhado página a página;
- aumentos = reduções no quadro.

**Quadro para o gestor:**
- etapa e item, e na HE/noturno a função a que pertencem; nas horas de equipamento, o equipamento;
- quantidades da rev. 2, da rev. 3 e da rev. 4;
- valores com fórmula;
- justificativa neutra: nos aumentos, a necessidade do **item** até 10/12 (não a da linha); andaime pelas montagens
  executadas;
- aba de premissas.
