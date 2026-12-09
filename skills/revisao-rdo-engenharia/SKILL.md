---
name: revisao-rdo-engenharia
description: Revisar ou conferir os RDOs da Engenharia (contrato 4600034921, arquivos principal / - Perfuratriz / - NR12) contra o grupo de WhatsApp "Apontamento de Ativ. Engenharia" — pessoas, horários, HE, equipamentos, textos e fotos — e listar erros e dúvidas. Use quando pedirem "avalia/revisa/confere os RDOs", "vê se o RDO está ok", "analisa os apontamentos de ontem", ou para estudar como o RDO é preenchido. Não é para os RDOs da Preparação (skill rdo-preparacao) nem para gravar o Apontamentos (skill extracao-rdo).
---

# Revisão dos RDOs da Engenharia

## Antes de começar
1. Leia `C:\Users\GSV\Desktop\Trabalho\_sistema\whatsapp_coletor\REGRAS_RDO_ENGENHARIA.md`. Ele tem a estrutura das abas, quem é quem no grupo, as regras de horário e HE, os equipamentos por bloco, o padrão dos textos e as armadilhas.
2. Leia a memória `revisao-rdo-engenharia-regras`, que lista o que **não** é erro, pelas respostas do João.
3. O coletor precisa estar no ar: processo `node coletor.mjs` e `whatsapp_coletor\estado.json` com "vivo" recente.

## Fontes
- **Grupo:** `Trabalho\_sistema\whatsapp_fotos\AAAA-MM-DD\mensagens.jsonl`, com os campos grupo, hora, remetente, texto e arquivo.
  - O nome do grupo tem espaço no fim: use `startswith('Apontamento de Ativ. Eng')`.
  - Leia também o "Informativo Andaime" (andaime e metragem).
  - O relatório do turno noturno chega às 06h–07h do dia seguinte.
- **RDOs:** os que o usuário baixou (`Downloads\RDO_nnnn-2026*.xlsx`) ou os oficiais em `G:\Drives compartilhados\RDO-CONTRATO-4600034921-ELETROMECÂNICO\RDO`.
  - Os oficiais são só leitura. Copie para uma pasta local antes de abrir.
  - O RDO do dia anterior serve de comparação de tendência.
- **Histórico de pessoa, PRT e horário:** `G:\Drives compartilhados\MEDIÇÃO AABA\Medições\Apontamentos\Apontamentos.xlsx`, aba APONTAMENTOS.

## Passos
1. **Ler os RDOs com as fórmulas calculadas:** `python -X utf8 scripts\ler_rdo.py "<glob>" <saida.txt>`. O script abre no Excel, só leitura, e nunca salva.
   - Pelo openpyxl o cargo, a hora e a HE saem vazios, porque são fórmulas sem valor gravado.
2. **Listar as mensagens do dia por remetente:** efetivo da manhã e relatório da tarde.
   - Confira a data **pelo conteúdo**: o encarregado copia o modelo e deixa a data velha.
3. **Comparar bloco a bloco** (encarregado → bloco, conforme a seção 1 do guia):
   - **Pessoas:** quem está no grupo e falta no RDO; quem está no RDO e não está no grupo, descontados os lançamentos fixos; duplicadas; trocas de frente.
   - **Horas:** horário da equipe e horário individual ("até 16:00", "13:00 as 17:00"); HE conforme a regra; troca de frente fechando o dia.
   - **Equipamentos:** a lista mobilizada do bloco com o horário da equipe; TAG certa; operador e sinaleiro de munck; andaime com a metragem.
   - **Textos:** "ID nnn –" nas PRTs com programação, TAG ou área na 5042; observações com a PT primeiro e depois as paradas com horário.
   - **Cabeçalho:** data, clima por período e páginas.
4. **Tendência:** compare a lista de cada equipe com os 5 dias anteriores. Quem sumiu sem justificativa e quem mudou de equipe viram pergunta, não erro.
5. **Relatório ao usuário**, com estas seções:
   - Erros prováveis
   - Pontos para conferir
   - Equipamentos
   - Equipes e nomes (variações que conferem e as que não conferem)
   - Dúvidas numeradas
   Cite RDO, aba, linha e o trecho do grupo em cada item.

## Regras
- **Não edite o RDO.** O Higor e o João ajustam à mão. Só edite se pedirem, e em cópia.
- Não aponte como erro o que o guia ou a memória dizem ser regra da casa. Na dúvida, pergunte.
- Nome parecido não é a mesma pessoa. Adelto (Engenharia) e Adalto (Preparação), por exemplo, são duas.
- A resposta do usuário que ensinar regra nova vai para a memória `revisao-rdo-engenharia-regras` e para o guia `REGRAS_RDO_ENGENHARIA.md`. Se mudar o comportamento do gerador, vai também para o `rdo_engenharia.py`.
- Os RDOs de 16/11 (5751–5753) são o exemplo resolvido: comparar o que foi apontado com as respostas do João de 17/11.
