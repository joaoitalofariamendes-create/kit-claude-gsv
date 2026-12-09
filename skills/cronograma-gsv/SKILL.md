---
name: cronograma-gsv
description: Cria ou revisa cronogramas de PRT no MS Project (.mpp) no padrão GSV/AABA do CR-GSV-DOP-B-26-5019, a partir do memorial descritivo, PQs, LMs e isométricos do projeto. Use quando pedirem para montar, criar, gerar ou revisar um cronograma, curva S ou RAE de uma PRT, ou para comparar revisões de um .mpp.
---

# Cronograma GSV (padrão CR-GSV-DOP-B-26-5019)

Ferramenta em `C:\Users\GSV\Desktop\Trabalho\Projetos\gerador_cronograma\`.
Python: `& $env:GSV_PYTHON` (sem a variável: `& "$env:LOCALAPPDATA\Programs\Python\Python314\python.exe"`), com `$env:PYTHONIOENCODING='utf-8'` e `-W ignore`.
Precisa do MS Project instalado.

| Comando | O que faz |
|---|---|
| `quantitativos.py <pasta MD E PROJETO> <saída.xlsx>` | junta os itens de todas as PQs e LMs (.xlsx e .xls) e lista os documentos com disciplina e revisão |
| `cronograma.py extrair <cronograma.mpp> <roteiro.xlsx>` | transforma um .mpp existente em roteiro, para partir de um cronograma parecido |
| `cronograma.py gerar <roteiro.xlsx> [--linha-de-base] [--substituir]` | gera o .mpp a partir do roteiro, com o nome `Código - Revisão - Título.mpp` |
| `pdf_para_md.py <pasta de projetos> <saída>` | converte os PDFs (texto e tabelas) em Markdown e gera um `INDICE.md`, com as revisões antigas separadas |
| `cronograma.py comparar <a.mpp> <b.mpp>` | mostra as diferenças tarefa a tarefa (estrutura e datas), por exemplo R0 contra R1 |

- O modelo `modelo_cronograma.mpp` é o 5019 sem tarefas. Ele mantém os calendários, os campos (QTD, Un, Índice Prod., Total HH, % Previsto, % Executado, Farol), os modos de exibição (Modo RAE, Produtividade, Programação Anglo), os filtros e a macro COLORIR_SUMARIO.
- `roteiro_modelo.xlsx` traz um exemplo completo de roteiro e a aba "Como usar" com a sintaxe.
- `exemplos\roteiro_5019.xlsx` é o 5019 inteiro em roteiro (294 tarefas, com as notas) e é a melhor referência de estilo.

## Fluxo

1. **Fontes**, todas somente leitura:
   - **Memorial descritivo** (ler com pdfplumber): escopo, limites de bateria, o que a Anglo fornece, o que está fora de escopo e as condicionantes de sequência. Exemplos do 5019: o sistema de incêndio precisa ficar operante, o Escopo 2 vem antes do comissionamento do Escopo 1, e parada ou tie-in só com autorização.
   - **Interfaces civis.**
   - **Proposta** (`PROPOSTA\PRT-...xlsx/pdf`, `Calculo_Horas`, `Histograma`): prazo, equipe e HH.
   - **Quantitativos:** rodar `quantitativos.py` na pasta `MD E PROJETO`.
   - **Isométricos e pranchas:** a aba Documentos traz a lista. Os DWG não dão para ler; os pesos vêm das LMs e PQs.
2. **Ponto de partida:** `extrair` de um cronograma parecido (pasta RAE do Planejamento: `PLANEJAMENTO - AABA\PLANEJAMENTO\<ano>\4 - RAE\<mês>\<data>\CRONOGRAMAS`) ou uma cópia do `roteiro_modelo.xlsx`. O roteiro fica na pasta de trabalho, nunca nas pastas de origem.
3. **Montar a aba Tarefas** no padrão abaixo.
4. **Gerar:** `gerar`, depois conferir o término contra o prazo da PRT e o caminho crítico, ajustar o roteiro e gerar de novo com `--substituir`. Leva de 1 a 2 min (300 tarefas: ~110 s).
5. **Entregar:**
   - O .mpp sai na "Pasta de saída" do roteiro, ou na pasta do roteiro se ela estiver vazia.
   - Gravar no Drive do Planejamento ou da PRT só depois de perguntar.
   - Avisar o usuário que, no Project, Alt+F8 → COLORIR_SUMARIO pinta os resumos.
   - Linha de base (`--linha-de-base`) só quando o cronograma for aprovado.

## Padrão do 5019

**Estrutura** (nível 2, nesta ordem):
1. Linha 1 (nível 1): `CR-GSV-DOP-B-aa-nnnn - Rn - TÍTULO`.
2. MARCOS DE PLANEJAMENTO: aprovação da PRT, início e término de cada bloco (ligados ao resumo com `chave II` e `chave TT`), marcos das frentes principais, término da execução, término do punch list e término da atividade.
3. AQUISIÇÃO E SUPRIMENTOS:
   - O processo de compra comum (sequência `COMPRA`) vem primeiro.
   - Depois, um resumo "Entrega de material — <pacote> <documento_rev>" por pacote.
   - Dentro dele, uma tarefa por família de material, com 10 dias depois de `compra.3` e recurso Aquisição.
4. FABRICAÇÃO — SEDE GSV: um pacote por conjunto, na ordem em que a obra monta.
   - Estrutura usa `FAB_ESTRUTURA`, suportes `FAB_SUPORTES` e fittings `FAB_FITTINGS`.
   - Tubulação é pré-fabricada em LOTES por entrega (`FAB_TUBULACAO`). Os lotes entram na oficina com cerca de uma semana de intervalo (1ª etapa do lote seguinte: `lote_anterior.1 II+5`).
   - Cada pacote depende da entrega do seu material.
5. MOBILIZAÇÕES (sequência `MOBILIZACAO`): depois do término da aquisição, mais uma folga, e antes da execução.
6. EXECUÇÃO, no calendário de montagem (seg–sáb, herdado pelos filhos). A hierarquia é Disciplina → `FRENTE n-X · <área ou equipamentos>` → tarefas.
   - n = equipe e X = frente dessa equipe.
   - Cada frente depende da mobilização e da entrega da fabricação dela.
   - Interfaces com a civil entram como marcos ("Vala aberta, escorada e liberada pela CIVIL", "Reaterro compactado - CIVIL").
   - Para fechar a disciplina, um marco "TÉRMINO DA <DISCIPLINA>" com todas as frentes como predecessoras.
7. SANAR PENDÊNCIAS: Punch List com `marco_término TT` (15 d no 5019) e recurso MOD-Sanar Pendencias.
8. DESMOBILIZAÇÃO: 2 d depois do punch, recurso MOD-Mobi / Desmi canteiro.
9. Escopo para depois (ex.: elétrica de 2027): bloco com `Ativa = Não`. Fica registrado sem mexer nas datas.

**Equipes nas tarefas de campo:**
- Toda tarefa tem Encarregado e Técnico de Segurança.
- Içamento usa Munck.
- Inspeção, END e teste hidrostático usam Técnico Qualidade.
- Locação e nivelamento usam Topógrafo.
- ART e teste de carga usam Engenheiro.
- Retoque usa Pintor.
- Solda de tubulação é feita por Soldador TIG; a de estrutura, por Soldador ER.
- Mais de uma pessoa: `Mecânico[2]`.

**Tubulação:**
1. Começa pelo trecho de referência (o "PONTO DE PARTIDA", ex.: os tubos principais junto às bombas).
2. Os lotes são montados na ordem de chegada, com solda de campo, END e teste por lote.
3. O teste hidrostático da rede nova é feito isolado, antes do tie-in.
4. Tie-in e trepanação ficam no fim.

**Pesos da curva S** (taxa dos recursos, campo % Previsto e % Executado = custo):
- Mão de obra direta: R$ 1/h.
- Fabricação: R$ 0,50/h.
- Aquisição e apoio: R$ 0,01/h.
- Equipamento: 0.

Com isso, a execução puxa o avanço. Não mudar sem combinar com o usuário.

**Durações:**
- Quem define é o planejador.
- Com `QTD` + `Un` + `Índice Prod.` (HH por unidade) e Dur vazia, o gerador calcula a duração pela equipe direta: recursos fora de APOIO e EQUIPAMENTO, 9 h/dia, arredondando para cima em meio dia.
- Os cronogramas antigos da GSV não têm índices. Ao usar um índice, citar a fonte na nota.

**Notas** são lidas no RAE pela Anglo; escrever em linguagem de obra:
- de onde vem o material (documento e revisão);
- `Materiais:` com uma linha por marca ou ISO (m, pç, kg) e `Peso total: x kg`;
- metragem e número de juntas do lote;
- pendências externas com data e registro (e-mail, ata, RDO).

Nas revisões, o histórico de problemas fica na nota da linha 1 (PROBLEMA nn — título / Situação / Descrição / Registros / Impacto) e é repetido na tarefa afetada.

## Revisão de um cronograma com avanço (Cerradinho r5 → r6, 31/10/2026)

O que deu errado na r5 e foi corrigido na r6, para não repetir:

- **Tarefa concluída não vira marco.** A r5 zerou a duração de 39 tarefas feitas, e as barras do histórico sumiram. Para
  dar como feita, grave o **início e o término reais** iguais aos da revisão anterior. Não mexa na duração.
- **Não deixe tarefas em agendamento manual**, nem os resumos. Com elas manuais, a duração e as datas se desencontram, e um
  resumo manual fica com datas velhas.
- **Datas via COM, em texto local:** `dd/mm/aaaa hh:mm`. Um `datetime` sem fuso entra como UTC e desloca tudo +3 h; a
  retomada da r5 ficou das 12:00 às 20:30.
- Tarefas com recursos parciais (`Encarregado[0,2]`) seguem o calendário dos recursos. Ao trocar a duração delas, as
  datas andam. Em tarefa concluída, mexa só nas datas reais.
- **Feche antes:** o `projeto()` recusa rodar com um Project aberto. A automação pegaria a janela do usuário e a fecharia
  sem salvar.
- **Conferir sempre:**
  - `comparar` contra a revisão anterior: os inícios das etapas que não mudaram ficam iguais e nenhuma tarefa vira marco;
  - o andamento informado pelo usuário em cada tarefa;
  - o término.
- Projetos em PDF: converter para Markdown com texto e tabelas (pdfplumber) e trabalhar pelo `INDICE.md`. É mais barato
  que abrir PDF por PDF, e o DWG não precisa ser aberto.

## HH e valor por função a partir de um .mpp (30/10/2026, PRT 5058)

Pedido típico: "ler o cronograma, mapear as tarefas pendentes, os recursos e as horas pendentes por função, com valores".
Scripts em `_sistema\_codex\3010_hh_5058` (detalhes e números na memória `hh-pendentes-5058-3010`):
1. `dump.py`: tarefas (nível, resumo, %, datas) e atribuições, pelo `projeto()` do `cronograma.py`.
2. `dump2.py`: horas por tarefa × recurso × dia com `Assignment.TimeScaleData(ini, fim, 8, 4, 1)`. Neste Project só
   o tipo **8** (trabalho) é aceito; o 1 dá "valor de argumento não é válido". As datas vão como texto `dd/mm/aaaa` e o
   valor sai em minutos.
3. `analise.py [--sem-fabricacao]`: valor = seg–sex × R$/hh + sábado × R$/hh × 1,75. A HE é paga a 175%, como nas
   linhas 1.5.2 da PRT; o R$/hh vem do total ÷ hh da PRT. Os asserts conferem que a soma das tarefas = o total por
   função = a curva mensal. Gera o xlsx com o mapa (por função, tarefas pendentes, por mês).
4. Para a apresentação, usar a skill `apresentacao-avanco-prt` com o visual GSV: tabela por função, curva mensal e
   horas por fase.
- Confira o título e o calendário do .mpp: o da 5058 dizia "PRT 5042". Uma função da PRT sem recurso no cronograma
  (ex.: Engenheiro) vai como aviso.
- Fabricação e pintura na sede são pagas por tonelada na PRT: ofereça a versão "sem fabricação".

## Cuidados

- O gerador abre o Project oculto e clica "Desabilitar Macros" sozinho no aviso de segurança. Se travar por 10 min, ele fecha só a instância que abriu.
- Não deixar o mesmo .mpp aberto no Project do usuário durante `gerar` ou `extrair`.
- **Calendário do projeto: deixe vazio** na aba Projeto. Trocar por outro (ex.: "Brasil Padrão FN 2052") faz o
  `ProjectSummaryInfo` travar o Project oculto até o limite de 10 min (Albioma, 18/11/2026).
- Recurso novo (aba Recursos ou só na tarefa) agora nasce com o calendário-base dos recursos do modelo (montagem). Antes
  ele nascia seg-sex e esticava as tarefas de campo; Vigia NR-33 e Detector de gases quase dobraram as durações (18/11).
- Rodar dois comandos seguidos que abrem o Project: espere o WINPROJ da rodada anterior fechar, senão `FileSave` dá
  "método não está disponível" e o .mpp não é gravado.
- Conferência depois de gerar (término, frentes, caminho crítico e histograma diário por função):
  `Clientes\Albioma\Cronogramas 2026-27\scripts\analise_mpp.py <arquivo.mpp> [histograma.xlsx]` (caminho absoluto).
- Roteiro grande em Python: os scripts `roteiro_ace.py`/`roteiro_aee.py` dessa mesma pasta montam o roteiro por código
  (equipes, índices com fonte na nota, sequências próprias de caldeiraria: FAB_TUBOS, FAB_SPOOL, FAB_SERPENTINA).
- O modelo abre no "Modo RAE" (tabela Entrada), que **não mostra** Anotações, QTD/Un/Índice, Total HH, trabalho,
  custo e restrição. Para mostrar sem mudar o modelo da Anglo: `Clientes\Albioma\Cronogramas 2026-27\scripts\colunas_visiveis.py
  <arquivo.mpp>` depois do `gerar`. Pelo COM com o Project oculto, `TableEditEx` falha ("método não disponível") e
  `TableFields.Add` só aceita argumentos **posicionais** (18/11/2026).
- `gerar` não sobrescreve sem `--substituir` e não deixa arquivo pela metade quando dá erro.
- Ida e volta conferida em 12/10/2026: `extrair` 5019 → `gerar` → `comparar` deu 0 diferenças de estrutura nas 294 tarefas e o mesmo término (26/01/2027). Datas só mudam onde o original tem avanço real.
