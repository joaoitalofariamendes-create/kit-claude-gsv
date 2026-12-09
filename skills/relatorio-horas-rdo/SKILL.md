---
name: relatorio-horas-rdo
description: "Apurar horas por serviço, função, pessoa e RDO, separando normais, extras e sábados a partir de PDFs ou planilhas. Use para relatórios de horas de serviços/oficina. Não grava Apontamentos nem gera BM."
---

# Relatórios de horas por serviço

## Fontes e identificação

- Ler a PASSAGEM e as memórias da área. Para o caso da oficina, consultar `horas-oficina-cavaletes-tambores-2910.md`.
- Identificar o lote pelo download e pelo conteúdo, não somente pelo número do RDO. Separar serviço/conjunto, data, número e arquivo: conjuntos diferentes podem repetir a numeração.
- Antes de extrair, copiar os arquivos para uma pasta de fontes do trabalho e registrar caminhos e SHA-256. Downloads pode ser limpo durante a tarefa. Preservar originais; nunca editar os Drives de RDO.
- Ler todas as tabelas de mão de obra, atividades e observações que afetem horários. Conferir visualmente nomes quebrados em várias linhas, intervalos vazios, efetivos e relatórios sem mão de obra. Equipamento ou foto não implica horas de uma pessoa.
- Para relatório documental, manter nome e função escritos no RDO; não substituir por cadastro ou completar abreviações. Para faturamento ou gravação em Apontamentos, aplicar o procedimento específico de cadastro/contrato. Essas fontes têm finalidades diferentes.
- Não fundir pessoas por semelhança. João confirmou que JELCIMAR BERTO DE LIMA e NELCIMAR BERTO DE LIMA são pessoas diferentes, inclusive nos dois RDOs de 17/09/2026.

## Apuração e classificação

- Calcular em minutos inteiros. Conferir horas informadas contra saída menos entrada menos intervalo declarado. Intervalo vazio permanece ausente; não inserir uma pausa presumida. Divergência vira ponto de atenção, sem corrigir silenciosamente o RDO.
- Confirmar a jornada aplicável. Para os serviços da oficina deste levantamento, João definiu em 29/10/2026: até 9h normais seg-qui, 8h sexta, excedente extra; sábado integral extra. Não generalizar para contratos, funções indiretas ou regras de faturamento diferentes.
- RDO da Engenharia (contrato 4600034921), observado nos RDOs de 26/10 a 16/11/2026:
  - HE acima de 9 h de segunda a quinta e acima de 8 h na sexta;
  - sábado e feriado são tudo HE (Finados, 02/11);
  - indiretos (FL.01 5022 e indireto do NR12) nunca têm HE;
  - turno noturno das 19:00 às 07:00 = 11 h, com 2 h de HE.
  Guia: `Trabalho\_sistema\whatsapp_coletor\REGRAS_RDO_ENGENHARIA.md`.
- Aplicar o limite normal por pessoa/data, cruzando os serviços recebidos. Ordenar as jornadas; não conceder o limite normal novamente em cada RDO. Horários sobrepostos ou identidade incerta exigem conferência antes de somar ou remover registros.
- Exemplo conferido: em 28/09 Nelcimar fez 07:00-11:30 nos tambores (4h30) e 11:30-17:30 nos cavaletes (6h), ambos sem intervalo preenchido. Preservar 10h30: 9h HN e 1h30 HE, alocada à atividade posterior nos cavaletes. Explicitar que serviços não fornecidos podem mudar essa divisão.
- Separar HN, HE em dias úteis, HE de sábado e demais categorias presentes. Não somar sábado outra vez dentro de HE úteis. Percentuais, domingos/feriados, noturno e valores financeiros dependem da regra aplicável; não importar HE50 de Preparação para outro contrato, nem inferir tarifa de um nome de serviço.
- Não estimar datas ausentes. RDO sem mão de obra identificável contribui com zero horas documentadas e continua no inventário.

## Entrega e conferência

- Mostrar totais por função, pessoa e RDO, com identificação dos conjuntos e a regra usada. Manter os lançamentos rastreáveis a arquivo/página, entrada, saída, intervalo e horas originais.
- Distinguir horas-homem de duração corrida, horas decimais de horas/minutos e total de pessoas distintas da soma dos efetivos diários.
- Conciliar cada RDO com seu efetivo declarado e cada linha com os horários. Totais por função, pessoa, RDO e classificação devem fechar com os lançamentos. Investigar discrepâncias; não ajustar um total manualmente.
- Aplicar as skills de PDF/planilha ao gerar arquivos. Conferir as páginas e todas as abas; recalcular e reabrir a planilha para verificar valores/fórmulas. Distinguir a verificação no gerador da realizada no Excel nativo.
- Em uma revisão, deixar claro qual arquivo substitui a entrega anterior. Não apagar fontes ou versões sem autorização.
- Preservar fontes, extratos, cálculo, decisões e verificações. Salvar fatos novos em memória compartilhada e atualizar PASSAGEM/espelho do Drive.

Execução de referência: `C:\Users\GSV\Documents\Codex\2026-10-21\to-rodando-uma-tarefa-no-claude\work\servicos_oficina_2910`.
Os scripts dessa execução estão presos ao lote e aos caminhos de 29/10; inspecionar e adaptar a seleção das fontes antes de reutilizar. Não são um comando genérico para o próximo lote.
