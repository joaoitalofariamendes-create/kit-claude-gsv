# Tendências de executado para revisar PRTs

Orientação de João, 23/10/2026: usar histórico representativo para detectar desequilíbrios previsíveis, principalmente mão de obra, e sugerir melhorias nas quantidades da proposta. Este procedimento apoia a decisão de revisão; não altera dados de execução nem autoriza cortes ou aumento do total.

## 1. Escolher uma base comparável

- Identificar PRT, contrato, revisão válida, quantidade prevista por função/etapa, período e data da posição. Usar o histórico disponível de ciclos fechados e o atual, sem presumir que o painel sozinho contenha toda a execução.
- Conciliar RDOs e Apontamentos com o medido/Acumulado e os acertos históricos. Executado ainda não medido também é obrigação a proteger; não somá-lo novamente quando já está na medição. Erro de extração, código/função trocado, transferência de PRT e atraso de medição não são evidência de baixa utilização. Registrar divergências antes de inferir sobra.
- Excluir simulações do executado. Identificar rascunhos/pendências de assinatura como execução provisória separada, sem descartá-los como zero ou liberar a verba que podem comprometer. Usar a versão válida dos RDOs substituídos e atribuir retroativos à data real do serviço, não à data do lançamento. Comparar fontes de mesma posição.
- Cruzar códigos e ocorrências com função pai, descrição, unidade e etapa. Somar frentes somente quando equivalentes. Mudança de revisão, nome da função ou código exige correspondência documentada; não tratar a linha nova como uma função que nunca trabalhou.
- Analisar na classificação de medição válida: aplicar remapeamentos/exclusões vigentes por PRT, conferindo fonte/regra (por exemplo, TIG/Chaparia medidos como MIG onde autorizado). Preservar a função original do RDO para rastreabilidade; não modificá-lo. Operador de Munck é controle interno, não entra como MO a faturar; conferir também o tratamento vigente do operador de PTA. Uma função remapeada não é ausência de trabalho.
- Separar HN, HE75, HE100 e adicional noturno para orçamento. Para HH físico, somar apenas faixas de trabalho mutuamente exclusivas: adicional noturno incide sobre horas já trabalhadas e não representa HH extra. Comparações financeiras precisam dos preços/fatores da proposta-base e das regras de indiretos; não usar o R$ ajustado do painel como preço original.
- Indiretos: toda a 5022, Rone em qualquer PRT e supervisores/planejamento da 5042 têm a jornada medida como HN conforme a regra vigente. Não somar HE do RDO outra vez à HN reclassificada. A linha de HE sem consumo pode decorrer dessa regra e exigir remanejamento para HN, sem representar verba livre.
- A série diária do painel é acumulada no ciclo. Se usada, conferir a semântica e obter os incrementos entre posições, respeitando reinício de ciclo, acertos e transferências. Não somar os acumulados diários nem transformar diferenças negativas em consumo positivo ou zero automaticamente.

## 2. Verificar se a amostra permite inferência

Registrar janela de datas/ciclos, dias com cobertura confirmada, lacunas de RDO, frentes/fases e mudanças de equipe, jornada ou escopo. Dia sem arquivo ou apontamento não vira zero; ausência de consumo só é evidência quando o registro está completo e a função era aplicável. Dias confirmados sem uso participam da análise; dividir só pelos dias em que a função apareceu inflaria a taxa.

“Amostra grande” significa cobertura suficiente da fase que será projetada, repetição de períodos comparáveis e comportamento compreensível/estável. Muitos dias de fabricação não representam automaticamente montagem, comissionamento ou parada. Não impor um número universal de dias/BMs, um percentual de uso ou confiança estatística inventada. Com poucos dados comparáveis, classificar a inferência como limitada e declarar o motivo.

Quando houver períodos suficientes, comparar a tendência de janelas equivalentes e verificar como uma projeção feita só com dados anteriores teria se comportado no período seguinte. Registrar o desvio observado; não chamar esse exercício de garantia. Mudança de fase/equipe pode invalidar a tendência antiga mesmo com histórico longo.

## 3. Analisar utilização e necessidade restante

Usar a granularidade que as fontes sustentarem (dia, semana ou ciclo), sem fabricar dados diários a partir de totais mensais. Por função/etapa, levantar:

- quantidade orçada, executado conciliado até a posição e consumo por período comparável;
- dias previstos de atuação e HH previstos até a posição, quando houver cronograma/histograma para sustentá-los;
- ritmo de HH por dia equivalente de operação, participação na equipe e evolução em janelas comparáveis;
- necessidade remanescente segundo frente/fase, saldo físico de serviço, cronograma atualizado e mobilizações/compromissos confirmados.

Quantidade orçada é a efetiva da fórmula, somando ocorrências equivalentes: conforme o modelo, efetivo × estimativa de uso ou quantidade já composta. Não usar a coluna “Quant.” isoladamente. Confrontar valor da linha com a tarifa unitária efetiva quando essa divisão for válida; não dividir pelo percentual de HE/noturno apresentado em K como se fosse tarifa. Validar unidades: HH de mão de obra, HM de equipamento e fração de mês não se somam entre si.

RDO/medição podem identificar apenas a PRT e o código, sem a etapa da proposta. Para cortar ou proteger uma linha de etapa, estimar a etapa a partir dos blocos do RDO da PRT, onde estão as atividades e as pessoas do bloco; a função vem dos Apontamentos. Aplicar as participações ao executado medido e declarar a estimativa, a parte não identificada e o pior caso como sensibilidade ([método da 5007](simulacao-5007-2410.md)). Uma fase conhecida pelo cronograma, sozinha, não cria vinculação individual inexistente no RDO.

Comparar participação entre funções como pista, não como equivalência de necessidade. Uma função de apoio pode trabalhar menos e continuar necessária. “Nunca apareceu” ou “aparece menos que outra” exige checar etapa de atuação, enquadramento, registro e necessidade futura. HH/custo menor não prova produtividade melhor; análise de produtividade depende de quantidade física executada comparável.

Para atividade recorrente e estável, uma estimativa possível é ritmo observado por dia equivalente × dias equivalentes restantes. Ela exige calendário/jornada e duração futura confirmados; não usar dias corridos quando a equipe atua em outro regime. Se existir serviço físico medido e produtividade comparável, confrontar o consumo com o saldo de serviço, sem inventar uma taxa. Quando a fase muda, estimar cada fase a partir de suas próprias evidências; não prolongar a média global.

Na 5007 (24/10):
- **Ritmo:** HN pelos últimos dias com o efetivo atual; HE75 por uma janela maior, porque é irregular.
- **Dia atípico** (remanejamento para outro RDO, ausências): fica fora do ritmo e dentro do executado.
- **Prazo:** dias úteis até a data-fim.
- **Outras fases:** o ciclo inteiro e o turno da noite encerrado entram só como sensibilidade. Nunca usar o máximo entre os cenários, porque ele mistura fases (achado do Codex na v1).

Quando houver obrigação de presença integral ou dedicação mínima, projetar a necessidade pelo calendário/regime e período de mobilização confirmado, confrontando a obrigação contratual vigente e eventuais exceções autorizadas. Baixa participação no histórico não dispensa pessoa ainda mobilizada nem autoriza faturar presença presumida como execução real. A memória `contrato-presenca-full-time.md` aponta as fontes MD/CMS; confirmar a regra aplicável à proposta e sua vigência antes de quantificar.

HE100 exige calendário de domingos/feriados e regime futuro confirmado; não extrapolar um evento pontual por média ou assumir zero porque não ocorreu na janela. Sem evento futuro conhecido, a 5007 manteve só o executado, como premissa declarada. Demais adicionais também dependem da jornada prevista. Em PRT encerrada, não projetar esforço recorrente novo sem reabertura/necessidade autorizada; preservar histórico, compromissos e desmobilizações pendentes. Executado fora da proposta deve ser tratado como necessidade de inclusão/remanejamento, sem inventar uma linha-base ou taxa de utilização contra orçamento inexistente.

**5019:** considerar o alerta do João sobre a dificuldade de previsão. Segmentar frentes, fases e mobilizações e consultar cronograma/histograma; identificar onde há histórico aplicável. Não afirmar automaticamente que toda a PRT tem pouca amostra nem extrapolar uma fase curta para toda a obra.

## 4. Transformar o sinal em sugestão de revisão

Projetar a necessidade total em quantidades separando executado até a posição e necessidade futura após a posição. Compromissos e reserva operacional justificada só entram adicionalmente quando não estiverem nessa necessidade. Sem percentual padrão de segurança; justificar qualquer reserva e evitar contar a mesma obrigação duas vezes. A projeção até o fim do ciclo não equivale à projeção até o fim da obra.

Para cada linha, mostrar quantidade-base menos necessidade total protegida. Resultado positivo é **candidato a redução**, sujeito à confirmação de que a quantidade não será usada; resultado negativo indica possível falta a cobrir. Não reduzir abaixo do executado/comprometido e não converter incerteza em economia disponível. Quantificar efeito financeiro aos preços da proposta-base, separando HN/HE/noturno e seus fatores. Se a fonte não sustentar a quantidade futura, deixar o valor remanejável sem estimativa.

Revisar os efeitos associados: quantidade de pessoas/estimativa de uso, HN, HE e noturno da função pai, mobilização/desmobilização e demais obrigações comprovadas. Não reduzir adicionais por percentual automático nem presumir que mudar horas exige nova mobilização: conferir equipe/jornada e o que já ocorreu. Preservar mobilização já executada e desmobilização pendente, evitando que a mesma liberação apareça em linhas diferentes.

Sugestões possíveis: redistribuir quantidade entre funções com uso sistematicamente diferente do previsto; reduzir previsão comprovadamente não necessária numa fase; proteger/aumentar quantidade de uma função com falta projetada compensando outra linha; corrigir mistura de códigos ou premissas de jornada. Toda sugestão deve manter o valor aprovado da PRT e respeitar as regras de preço, aprovação e remanejamento da skill principal. Não alterar RDOs, preços ou horas para fazer o histórico caber na proposta.

## 5. Entregar evidência e revisar com o Claude

Apresentar quadro por PRT/revisão, função/código/etapa, janela e cobertura da amostra, previsto, executado, tendência, necessidade futura, candidato de quantidade/R$, hipótese/justificativa, fonte e pendência. Distinguir observação, projeção e corte confirmado. Classificar a confiança de forma qualitativa e fundamentada (por exemplo, histórico representativo versus mudança de fase ou lacunas); isso não é probabilidade estatística.

Sugerir a decisão concreta e o que falta confirmar. Quando não houver base para cortar, indicar a investigação útil em vez de sugerir uma verba fictícia. Manter separadas a análise do executado real e a simulação da revisão.

Pedir ao Claude Code revisão da comparabilidade, cobertura, contagem de HH/adicionais, mudanças de fase, compromissos protegidos e efeito financeiro. Codex confere as críticas nas fontes e incorpora correções (quando o Claude produz, o Codex revisa, como na 5007); registrar discordâncias, conclusão e limites da revisão. Atualizar memória/PASSAGEM com as decisões e sincronizar a skill. O helper `auditar_prt.py` não executa essa análise de tendências.
