# Kit Claude GSV

Skills, plugins, agentes e economia de uso do Claude Code do João, prontos para instalar em outro PC da GSV.
Repositório privado: só entra quem o João adicionou como colaborador.

## Para o André: como instalar

1. Instale o Claude Code e entre com a sua conta do Claude.
2. Aceite o convite do GitHub que o João mandou para o seu e-mail.
3. Abra o Claude Code e cole a mensagem abaixo:

```text
Instala o Kit Claude GSV do João, que está no repositório privado joaoitalofariamendes-create/kit-claude-gsv.
1) Se faltar Git ou GitHub CLI: winget install -e --id Git.Git e winget install -e --id GitHub.cli
2) Se o GitHub CLI não estiver logado: rode gh auth login --web e me diga o código para eu entrar no navegador
3) gh repo clone joaoitalofariamendes-create/kit-claude-gsv "$HOME\kit-claude-gsv" (se já existir: git pull)
4) Leia o README.md de lá e siga a seção "Para o Claude".
```

Quando terminar, feche e abra o Claude Code. Para aprender a usar, pergunte: **"como eu uso o kit?"**

## Para o Claude: o que fazer depois de clonar

1. Rode, a partir da pasta do kit (demora alguns minutos na primeira vez):
   `powershell -NoProfile -ExecutionPolicy Bypass -File "$HOME\kit-claude-gsv\instalar.ps1"`
   Ele instala o que faltar (Git, GitHub CLI, Python 3.12 e bibliotecas, Node, uv, FFmpeg, Java, RTK, Claude Code), copia
   skills, agentes e o comando `/caveman` para `~/.claude`, grava o bloco do kit no `~/.claude/CLAUDE.md` (o resto do
   arquivo fica igual), põe os hooks do RTK e do PDF (pdf-md) no `settings.json` (com cópia antes), instala os plugins e
   configura REA e editonny.
   Pode rodar de novo: só instala o que falta.
2. Se o winget pedir permissão de administrador ou um programa não instalar, explique ao usuário em uma frase o que fazer
   e rode o script de novo. Não contorne aviso de segurança.
3. Relate só os avisos (`!!`) do fim da saída.
4. Leia `skills/kit-claude-gsv/GUIA.md` e ensine o usuário de forma simples: o que pedir para a GSV, para criar coisas e
   para economizar, com uma frase de exemplo cada. Termine dizendo que ele precisa fechar e abrir o Claude Code.

## O que vem no kit

- **GSV / contrato AABA**: nf-rm-romaneio, book-bm, revisao-prt-gsv, simulacao-faturamento-prt, apresentacao-avanco-prt,
  cronograma-gsv, tributos-precos-gsv, gsv-design, extracao-rdo, rdo-preparacao, revisao-rdo-engenharia, relatorio-horas-rdo.
- **Criar e planejar**: plugins superpowers, frontend-design, unslop, egm (skill `elefante`), context7; skills idea-refine,
  interview-me, spec-driven-development, planning-and-task-breakdown, incremental-implementation, test-driven-development,
  debugging-and-error-recovery, code-review-and-quality, doubt-driven-development, source-driven-development,
  security-and-hardening, git-workflow-and-versioning, context-engineering, untangle-codebase, graphify, find-skills,
  ocr-document-processing-skill, reverse-engineer-anything, reverse-api-engineer, craft-anything; editonny (vídeo, baixado
  da fonte oficial).
- **Economia de uso**: caveman (nível ultra, sempre ativo), RTK (hook que encurta a saída de comandos), pdf-md (hook que
  troca a leitura do PDF pelo texto convertido: PDF longo gasta bem menos), `/passa` e `/pega` (passar tarefa entre duas contas).
- **Agentes**: Code Reviewer, Minimal Change Engineer, Data Engineer, Frontend Developer, PDF Engine Architect,
  Mobile App Builder, Voice AI Integration Engineer, Data Visualization Engineer, Senior Project Manager, Reality Checker,
  Executive Summary Generator, Financial Analyst, Document Generator, Civil Engineer.
- **Kit**: skill `kit-claude-gsv` (atualizar, conferir, guia).

Ficam de fora, por serem da infraestrutura pessoal do João: WhatsApp pessoal, publicação do app RDO no servidor,
revisão pelo Bedrock (Ergo), skills e conector da AWS, rotina de passagem João↔Codex e as memórias.

## Para o João: publicar uma atualização

Edite ou copie as skills para `skills/`, faça commit e push. O André atualiza dizendo "atualiza o kit" ao Claude.
As skills de terceiros mantêm as licenças que vieram nas pastas delas.
