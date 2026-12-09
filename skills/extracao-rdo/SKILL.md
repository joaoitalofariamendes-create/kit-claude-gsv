---
name: "extracao-rdo"
description: "Use ao processar RDOs (Relatórios Diários de Obra) novos no projeto jovem_aprendiz/extrator_rdo.py — extrair, casar nomes/funções com o cadastro de colaboradores e validar antes de rodar em produção."
---

# Extração de RDOs (jovem_aprendiz)

Procedimento para quando o usuário pedir algo como "tem RDOs novos na pasta, faça a extração considerando nossos critérios de verificação de nomes e funções" (ou "apaguei alguns RDOs da planilha e do histórico, vamos refazer"), no projeto `jovem_aprendiz` (VS Code + Claude Code).

O objetivo é casar nomes extraídos de RDOs (PDF, via extração automática, portanto sujeitos a abreviação, erro de digitação, acento faltando, cargo colado ao nome) contra a lista fechada de colaboradores cadastrados (aba COLABORADORES do Apontamentos.xlsx), gravando o resultado na planilha de apontamentos — SEM nunca inventar ou corrigir um nome por conta própria.

## Ambiente

- `python` não está no PATH. Usar `& $env:GSV_PYTHON` (gravado pelo configurar.ps1).
- Arquivos de produção: `G:\Drives compartilhados\MEDIÇÃO AABA\Medições\Apontamentos\` (`Apontamentos.xlsx`, `historico_rdos.txt`, `correcoes_confirmadas.json`, `auditoria_ultima_rodada.txt`).
- Pastas de RDO: `G:\Drives compartilhados\RDO-CONTRATO-4600034921-ELETROMECÂNICO\RDO` (eletromecânico) e `G:\Drives compartilhados\RDO-CONTRATO-4600034471-PREPARAÇÃO-DE-CARGAS\CONTRATO-4600034471-PREPARACAO-DE-CARGAS` (preparação de cargas, com subpastas por dia). Os PDFs só são lidos, então podem ser lidos direto do G:.
- Sem `ANTHROPIC_API_KEY`, o extrator não chama a API: todo texto que não está em `correcoes_confirmadas.json` cai em "SEM MATCH" e é resolvido aqui no Claude Code, sem custo extra.

## Regra geral: nunca rodar direto em produção

Sempre validar numa cópia isolada antes de tocar nos arquivos reais. Fluxo:

1. **Descobrir RDOs pendentes**: comparar os PDFs com "RDO" no nome (as duas pastas, recursivo) contra o `historico_rdos.txt`. Anotar a data de modificação de cada PDF — um RDO **substituído** depois de processado (data de modificação recente) é sinal de que linhas antigas dele podem estar erradas na planilha.
2. **Conferir o estado da planilha**, aba por aba, para as datas do lote: quando o usuário diz que apagou RDOs, normalmente apagou os APONTAMENTOS, mas a aba MEDICOES_VOLUMES pode continuar cheia. Verificar também se sobrou alguma linha de APONTAMENTOS com o RDO do lote na coluna RDO.
3. **Copiar para o scratchpad**: `Apontamentos.xlsx`, `historico_rdos.txt` e `correcoes_confirmadas.json`, e guardar à parte uma cópia intocada do histórico original e da planilha (a rodada de teste anota os RDOs no histórico da cópia, e as comparações seguintes precisam do original).
4. **Ler os comentários de todos os RDOs do lote**: extrair o texto (pdfplumber `extract_text`) e isolar os blocos "COMENTÁRIOS CONTRATADA" e "COMENTÁRIOS FISCALIZAÇÃO" de cada RDO, lendo um a um (não só por regex). Procurar correções e observações que afetam apontamento: horário diferente da tabela ("trabalhou até as 12:00"), desmobilização ("desmobilizado a partir de..."), inclusão, troca de nome/projeto/item, "onde se lê / leia-se". Conferir cada uma contra a linha da tabela e **decidir com o usuário antes de gravar**. Correção confirmada vai para as listas `AJUSTES_DE_HORARIO_DECLARADOS` / `AJUSTES_DE_PROJETO_DECLARADOS` / `AJUSTES_DE_NOME_DECLARADOS` / `AJUSTES_DE_ITEM_DECLARADOS` / `INCLUSOES_DECLARADAS` do extrator, para se reaplicar em reprocessamentos.
   - "NÃO COMPÕES HORAS PARA HH" é cabeçalho fixo da seção "Horas à disposição", não é correção.
   - Nos RDOs da preparação de cargas os comentários da fiscalização vêm vazios; lá só há a lista de atividades.
   - "Wellington Pereira encontra-se operando a PTA" já é coberto pela regra de operador de PTA do extrator.
5. **Rodar o teste isolado**: um `rodar_teste.py` que faz `import extrator_rdo as ex`, sobrescreve `ex.PLANILHA_OFICIAL`, `ex.ARQUIVO_BKP`, `ex.LIVRO_DE_PONTO`, `ex.CORRECOES_CONFIRMADAS` e `ex.RELATORIO_AUDITORIA` com os caminhos do scratchpad (com `assert` de que todos apontam para lá), remove `ANTHROPIC_API_KEY` do ambiente e chama `ex.processar_rdos()`.
6. **Resolver os "SEM MATCH"**: buscar fragmentos do nome na aba COLABORADORES para desempatar. Regras de casamento do usuário:
   - Variante com sufixo (`_MIG`, `_TIG`, `_SOLD`, `_MEC` etc.) é a mesma pessoa em outra função — só usar a variante com sufixo quando a especialização estiver explícita no RDO; senão usar a variante sem sufixo.
   - "MANOEL JUNIOR" sem sobrenome no RDO é sempre MANOEL JUNIOR CAMPOS DOS SANTOS, nunca MANOEL DOS ANJOS OLIVEIRA JUNIOR.
   - "ANDRÉ LUIS" sem sobrenome é ANDRE LUIZ CARMO SANTANA, não ANDRE LUIS SILVA.
   - Nunca devolver um nome inventado ou corrigido — sempre a grafia exata do cadastro; o cargo do RDO é só pista de desempate, comparado por sentido.
   - Linha de atividade que vazou para a coluna de colaborador ("SOLDAGEM DAS PROTEÇÕES.") é gravada como `{"nome": null}` — "não é pessoa".
7. **Gravar as decisões** em `correcoes_confirmadas.json` (`{texto_bruto: {"nome": ..., "funcao": ...}}`, chave exatamente igual ao texto bruto da auditoria).
8. **Conferir que ninguém ficou de fora nem entrou errado** (atenção máxima):
   - **Preparação de cargas**: o RDO declara "Total MOD N" — comparar com o número de apontamentos extraídos por RDO; tem de bater 100%. Linha com horário e sem nome na tabela (ex.: RDO 1034) é linha vazia do formulário, não pessoa perdida — confirmar renderizando a página.
   - **Eletromecânico**: esses RDOs não preenchem o total de MOD/MOI, e a extração de texto simples embaralha a tabela, então contagem por regex ou por coordenada não é confiável. Melhor conferência: o **xlsx do mesmo RDO** (mesma pasta) — ler as abas visíveis (coluna B nome, I/J horário, inclusive a de indiretos) e comparar pessoa a pessoa e horário a horário com as linhas extraídas, em TODOS os RDOs do lote (17/10/2026: 468 = 468, 0 divergência). Sem xlsx, conferir visualmente pelo menos o maior RDO: renderizar as páginas (`page.crop(...).to_image(resolution=110).save(...)`).
   - Desde 07/10/2026 os PDFs trazem a aba REGISTRO FOTOGRÁFICO: legendas ("FOTO 05", "PROJETO — PROJETO —", observações) caem em SEM MATCH e são gravadas como `{"nome": null, "funcao": null}`.
   - Na auditoria: "DESCARTADA" com dois horários na linha só pode ser equipamento (micro-ônibus etc.) ou linha vazia; conferir as de "NAO E PESSOA" (textos únicos) e as "REPETIDA NA RODADA" (linha duplicada no mesmo RDO com horário idêntico é normal).
   - Revisar todos os pares únicos "texto bruto → nome gravado" e checar no cadastro os que não compartilham sobrenome.
   - Ausência suspeita de alguém (ex.: operador de PTA faltando em dias seguidos): confirmar no texto do PDF que a pessoa realmente não está no RDO.
   - Operadores de PTA por tag desde 15/10/2026 (GSV027 Wellington, GSV030 Sérgio, GSV022 Manoel Junior, GSV028
     Rodrigo Gomes; dia inteiro, qualquer PRT): conferir no bloco "[F]" a função gravada contra as tags medidas no dia.
     Tag nova sem dono e PTA sem tag saem em "[PTA?]". Memória `operador-pta-wellington-manoel`.
   - Operador declarado no RDO ("PTA GSV028 operada por Eliano da Silva", decisão de 19/10/2026: "não cobramos pela função dele, só pelas horas da PTA"): o extrator grava essa pessoa como OPERADOR DE PTA naquele RDO e dia (`operadores_declarados`). Se o nome não casar com exatamente uma pessoa apontada no mesmo RDO, sai em "[AVALIAR]" para decidir com o usuário.
   - **HE escrita à parte:** o extrator só grava início e fim. Linha com saída no fim da jornada e HE na coluna L (formato do Higor em 16/10/2026: 07:00–16:00 com "HE 03:00" para quem ficou até 19:00) perde a HE na medição. Listar essas linhas e, com o usuário, gravar a saída real (sexta: expediente até 16:00, então até 19:00 = 3 h de HE). A Erica escreve a saída real (07:00–19:00).
   - Nomes parecidos não se resolvem por semelhança: ADALTO BATISTA (Preparação), ADELTO BATISTA (equipe do Tiago, GRC) e ADEILTON JOSE são três pessoas.
   - PTA apontada nunca fica sem medição. Se o RDO traz só a tag, sem a altura, conferir `TAG_ALTURA_PLATAFORMA_CONHECIDA` no extrator (GSV022 e GSV028 = 15 m); tag nova vai para o usuário antes de gravar.
9. **Comparar TODAS as medições geradas pelos RDOs com as que já estão na planilha** (não só as linhas novas): rodar o extrator numa cópia com `carregar_bases` devolvendo `medicoes_existentes` vazio e `anexar_linhas_excel` só capturando as linhas. A chave de duplicata inclui a quantidade, então medição antiga com quantidade diferente **não é substituída — soma** (caso de 24/09/2026: Guindauto PRT 5042 com 18 h em 08/09 vindo da versão antiga do RDO 5549; sem apagar a linha antiga, ficaria 27 h). Linhas antigas divergentes são apresentadas ao usuário, e só apagadas com a confirmação dele. Linhas manuais (mobilização, fornecimento, estrutura metálica, septo/junção de leito) não vêm de RDO e ficam como estão.
10. **Regra de sábado/domingo/feriado**: em dia não útil a máquina só é medida se houve gente apontada **no mesmo contrato** da máquina (`contrato_aaba`: PREPARACAO ou ELETROMECANICO, refinado pelo usuário em 24/09/2026). Bloqueios listados em "[FDS]" são esperados. Se um dia novo for liberado por algo que antes não liberava, perguntar.
    - **Micro-ônibus** (usuário, 17/10/2026): só é medido se, no MESMO RDO, houver gente apontada na mesma PRT dele (`_eh_micro_onibus` no extrator; sai no "[FDS]" com o motivo). Caminhonete continua pela regra do contrato (o motorista apontado libera).
    - **Andaime é medido por montagem** (R$/m): o mesmo valor repetido em dias sem montagem citada ou sem gente no bloco é sobra do modelo do RDO — mostrar ao usuário. Medição que o usuário decidir não medir vai para `MEDICOES_DESCONSIDERADAS` no extrator (presa ao arquivo do RDO, com motivo), para o reprocessamento não trazer de volta.
11. **Revalidar**: repetir o teste numa cópia limpa, já com decisões, correções declaradas e remoções aplicadas pelo mesmo script de preparação que será usado em produção. Conferir: 0 "SEM MATCH", 0 duplicatas de data/projeto/item em MEDICOES_VOLUMES, correções aplicadas (bloco "[C]").
12. **Antes de produção**:
    - Conferir por hash que `Apontamentos.xlsx` e `historico_rdos.txt` de produção continuam iguais às cópias testadas.
    - Checar se existe `~$Apontamentos.xlsx` (planilha aberta). Se houver um Excel invisível e sem janela segurando a trava (instância órfã de automação), perguntar ao usuário antes de encerrar o processo e apagar a trava.
    - Salvar snapshots na pasta Apontamentos: `Apontamentos_SNAPSHOT_<timestamp>.xlsx`, `historico_rdos_SNAPSHOT_<timestamp>.txt`, `correcoes_confirmadas_bkp_<timestamp>.json`.
13. **Rodar em produção**: o mesmo script de preparação (decisões, remoções de linha via Excel COM, nunca openpyxl) e depois `extrator_rdo.processar_rdos()` real. A saída tem de bater número a número com o último teste.
14. **Conferência final** nos arquivos de produção: total de linhas antes/depois de cada aba, duplicatas, as correções declaradas gravadas, o histórico com cada RDO na sua linha, sem trava do Excel restante.
15. **Reportar ao Senhor João**: resumo curto (RDOs, apontamentos, medições novas, bloqueios de fim de semana, decisões aplicadas, problemas corrigidos no caminho, pontos só para registro como desmobilizações) + caminho do `auditoria_ultima_rodada.txt` e do snapshot. Sem preâmbulo.

## Notas

- `historico_rdos.txt` editado à mão pode ficar sem quebra de linha no final; desde 24/09/2026 o `anotar_na_memoria` acrescenta a quebra sozinho, mas vale conferir que o primeiro RDO anotado não grudou na última linha.
- Nomes de scripts e arquivos acima são os observados no projeto; se tiverem mudado, achar os equivalentes atuais antes de seguir o fluxo.
- Este fluxo é sempre roda-teste-antes-de-produção — mesmo que pareça um lote pequeno ou óbvio.

## Como o RDO da Engenharia é preenchido (estudo de 17/11/2026)

Guia completo: `Trabalho\_sistema\whatsapp_coletor\REGRAS_RDO_ENGENHARIA.md` (skill `revisao-rdo-engenharia`). O que
importa para a extração:
- **Indiretos não têm HE.** Isso vale para a FL.01 (5022) e para o indireto do NR12, por regra da casa. O horário de
  saída deles varia (Elizeu até 21:30, Higor até 19:00) e vale como está.
- **Andaime tubo roll:** o número na coluna Total é a metragem do dia (73, 82…), não hora. Nos outros dias a linha vem
  com XX.
- **Turno noturno** (aba "FL.03 ( NOTURNO )", 5019): das 19:00 às 07:00, 11 h de total e 2 h de HE. Em 12/11 o total
  saiu 12 h.
- **Lançamentos fixos que nunca aparecem no grupo:** turma da FL.01, indireto do NR12 (Ednaldo, Gabriel V. Martins,
  João Pedro, Mateus V. Fernandes), Rone Novaes, Idelcar, Alex F. Mendanha (5008) e Miria (bloco do Humberto).
- **Nomes:**
  - "Mateus Batista costa" é MATEUS PEREIRA COSTA.
  - Adelto Batista (Engenharia) e Adalto Batista (Preparação) são duas pessoas.
- **TAGs certas:** TCC008 (o RDO traz "TC008") e G558 (o RDO traz "GG558").

## Lições recentes (lote 5694–5696, 29/10/2026)

- **Console:** rodar o extrator com `PYTHONIOENCODING=utf-8`. Sem isso, o print final "✅" quebra no console cp1252. A
  gravação acontece antes do print, mas a rodada parece ter falhado.
- **Pessoa nova, fora do cadastro** (ex.: "DEBIR UCHÔA AJUDANTE"): procurar o nome completo no certificado de
  integração Anglo, em `Downloads\INTEGRAÇÃO 2026 <NOME>.pdf`. É um PDF escaneado: renderizar a página e ler.
  - Incluir no COLABORADORES via Excel COM, no mesmo script de preparação do teste e da produção, com a função do RDO.
  - Salário e matrícula ficam em branco, como o João fez com o Rodolfo em 28/10 (o salário não entra no extrator, no
    Caderno nem no gerador). **O SEXO é obrigatório** (MASCULINO/FEMININO): sem ele a HHT conta a pessoa no efetivo
    total mas em nenhuma coluna de homens/mulheres, e a soma não fecha (João, 26/11/2026: 9 pessoas corrigidas).
  - Avisar o usuário e pedir o salário só se algum estudo de custo precisar.
- **Varredura de horas:** a varredura compara o Total/HE do RDO com o `classificar` do Caderno. Toda divergência é
  conferida no PDF assinado (renderizar a tabela quando o texto vier rotacionado) e vira entrada em
  `guia_medições\regras_horas.py` → `PELO_RDO`. Fazer backup `.bak-<data>` e rodar o autoteste do módulo.
  - Casos típicos: 07–19 com HE 00:00 = 11/0; turno partido 17–19 depois de 07–17 em outra PRT = 2/2.
  - A varredura tem de terminar com 0 divergências.
- **Painel depois do lote:** mexer em `regras_horas.py` invalida o cache do painel. O `acompanhamento_prts.py` refaz
  o ciclo inteiro, cerca de 4 min por dia (70 min ou mais no fim do ciclo): rodar em segundo plano. O painel da
  Maraísa é https://claude.ai/artifact/De6MdYxQCppMdP7udmBnp8 (memória `acompanhamento-prts-ao-vivo`).
- Scripts do lote: `Trabalho\_sistema\_codex\2910_extracao\scripts_claude`, com `rodar2910.py --pastas <2 pastas
  oficiais>`, `preparar_2910.py`, `conf_xlsx.py` e `varredura.py`. Copiar para uma pasta nova e trocar a faixa de RDOs.
  Versão mais nova: `_codex\1811_extracao` (aceita o nome `RDO_5754-2026...` e lê xlsx recalculado de `<scratch>\xlsx`).
- **xlsx sem valor calculado** (18/11, Perfuratriz 5752/5755): openpyxl `data_only` devolve None no cargo e nas horas e
  a conferência acusa "xlsx 0". Copiar o xlsx para o scratchpad, `CalculateFull` + salvar pelo Excel COM e conferir na cópia.
