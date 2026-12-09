# Como usar o Claude com o kit (guia rápido)

Você não precisa decorar comando. Escreva o que quer em português normal. O Claude escolhe sozinho a ferramenta certa.
Os comandos com barra (/) são atalhos para quando você quiser chamar uma ferramenta pelo nome.

## 1. Trabalho da GSV (contrato AABA)
Precisa do Google Drive da GSV aberto no computador. Exemplos do que pedir:
- "Monta a NF-RM do romaneio 26-5123 da PRT 5008": monta a planilha de pedido de nota.
- "Simulação de faturamento da PRT 5008 até 31/12": projeção pela tendência dos últimos dias.
- "Faz a apresentação de avanço da PRT 5008": PowerPoint com curva S, na Área de Trabalho.
- "Revisa os RDOs da engenharia de ontem": lista erros e dúvidas dos RDOs.
- "Monta o book do BM da PRT 5008" e "acha as fotos sem data".
- "Revisão da proposta da PRT 5008 sem mudar o valor aprovado".
- "Cronograma da PRT 5008 no MS Project".
- "Quanto fica o preço líquido com o BDI?" ou "como fica o imposto em 2027?": regras de tributos e reforma tributária.

## 2. Criar coisas
- **Planejar uma ideia**: "vamos conversar sobre uma ideia: ..." ou `/elefante`. Ele pergunta, critica e organiza antes de fazer.
- **Página, site ou tela bonita**: "faz uma página de apresentação da GSV". Se ficar com cara de "feito por IA", peça "unslop nessa tela".
- **Planilha, Word, PowerPoint, PDF**: "faz uma planilha de ...", "transforma isso num PDF".
- **Programa ou automação**: "quero um programa que ...". Ele planeja, mostra o plano, faz em partes e testa cada uma.
- **Vídeo**: "edita esse vídeo tirando as pausas e pondo legenda" (ou `/editonny`).
- **Entender um código ou pasta grande**: `/graphify` e depois pergunte o que quiser sobre ela.
- **Especialista**: "usa o agente Financial Analyst para analisar ..." (também há Civil Engineer, Document Generator,
  Executive Summary Generator, Senior Project Manager, Reality Checker, Code Reviewer, entre outros).

## 3. Economizar uso (já está ligado)
- **Respostas curtas (caveman, nível ultra)**: o Claude responde bem enxuto, com abreviações e setas, para gastar
  menos. Quer explicação completa? Diga "explica normal" ou "normal mode". Para voltar: `/caveman ultra`.
  Mais legível, gastando um pouco mais: `/caveman full` ou `/caveman lite`.
- **RTK**: encurta sozinho o que os comandos mostram. Não precisa fazer nada.
- **PDF em texto (pdf-md)**: quando o Claude abre um PDF, ele lê o texto convertido em vez do PDF. Livro de BM, PQ
  ou memorial grande gasta bem menos. Automático. Se ele precisar ver foto, carimbo ou assinatura, olha a página como imagem.
- **Trocou de assunto? Digite `/clear`**: começa conversa nova, sem carregar a anterior. É o que mais economiza.
- **Tarefa simples**: `/model sonnet` gasta menos. Tarefa difícil: `/model opus`.
- **Duas contas do Claude na mesma pasta**: `/passa` deixa a tarefa para a outra conta e `/pega` a retoma.

## 4. Manter em dia
- "Atualiza o kit": puxa as novidades que o João publicar e instala.
- "O kit está funcionando?": confere tudo e diz o que falta.
- Depois de atualizar, feche e abra o Claude Code.

## 5. Cuidados
- O Claude pede confirmação antes de mexer em planilha de produção ou mandar e-mail. Leia antes de dizer "sim".
- Não cole senha na conversa.
