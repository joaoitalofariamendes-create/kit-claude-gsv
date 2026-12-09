---
name: kit-claude-gsv
description: Atualizar, conferir e explicar o Kit Claude GSV (skills, plugins, agentes, caveman, RTK e pdf-md que vieram do repositório do João). Use quando o usuário disser "/kit-claude-gsv", "atualiza o kit", "o kit está funcionando?", "como eu uso o kit", "o que eu tenho instalado", "me ensina a usar" ou quando uma skill da GSV não achar uma pasta do Drive.
---

# Kit Claude GSV

O kit fica clonado em `%USERPROFILE%\kit-claude-gsv` (repositório privado `joaoitalofariamendes-create/kit-claude-gsv`).
O guia de uso para o usuário é o `GUIA.md` ao lado deste arquivo.

## Atualizar ("atualiza o kit")
1. `git -C "$env:USERPROFILE\kit-claude-gsv" pull --ff-only`. Se pedir login: `gh auth login --web` (o usuário entra no
   navegador com a conta GitHub dele) e `gh auth setup-git`, depois repita.
2. `powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\kit-claude-gsv\instalar.ps1"` (demora uns
   minutos na primeira vez; depois só confere).
3. Leia o fim da saída: relate só os avisos (`!!`) e diga que é preciso fechar e abrir o Claude Code para carregar.
   Não relate o que deu certo item por item.

## Ensinar a usar ("como eu uso", "me ensina")
Leia `GUIA.md` (nesta pasta) e explique em linguagem simples, com 3 a 5 exemplos de frases que ele pode digitar.
Se a pergunta for sobre uma coisa só, responda só ela, com um exemplo.

## Conferir ("está funcionando?", "o que tenho instalado")
Rode e resuma em poucas linhas: `claude plugin list`, `rtk --version`, `python -c "import openpyxl, pandas, pptx, graphify"`,
quantas pastas com `SKILL.md` existem em `%USERPROFILE%\.claude\skills`, e se `%USERPROFILE%\.claude\CLAUDE.md` tem o
bloco `kit-claude-gsv:inicio`. Faltou algo: rode o passo "Atualizar".

## Caminhos das skills da GSV
As skills da GSV (nf-rm-romaneio, book-bm, revisao-prt-gsv, simulacao-faturamento-prt, cronograma-gsv, RDO...) foram
escritas no PC do João e citam caminhos dele:
- `G:\Drives compartilhados\...`: precisa do Google Drive para computador logado na conta da GSV com acesso aos drives
  compartilhados. Não achou o `G:`: procure a letra em que o Drive montou e use a mesma pasta abaixo dela. Não achou o drive
  compartilhado: diga ao usuário que precisa pedir acesso ao João.
- `C:\Users\GSV\...` (Desktop, Trabalho): troque `C:\Users\GSV` pela pasta do usuário deste PC. Se a pasta `Trabalho`
  não existir aqui, avise que aquela parte só roda no PC do João e faça o que der com os arquivos do Drive.
- Scripts que mandam e-mail pelo `gmail_gsv` (ex.: `nf-rm-romaneio/scripts/responder.py`) só existem no PC do João: aqui,
  gere a planilha e entregue o texto da resposta para o usuário mandar.
Nunca grave em planilha ou pasta de produção do Drive sem copiar antes e sem o usuário confirmar.
