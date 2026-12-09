---
name: rdo-preparacao
description: Gerar os RDOs da Preparação de Cargas (contrato 4600034471) a partir dos relatos do grupo do WhatsApp "Apontamento de Ativ. Preparação de Cargas" e copiá-los para a pasta oficial no Drive. Use quando pedirem "gera os RDOs da preparação", "RDOs que ainda não estão na pasta oficial", "RDO do Gilmar/Artur/Adalto/caldeiraria/noite". Não é para RDO da Engenharia (rdo_engenharia.py) nem para extração (skill extracao-rdo).
---

# RDOs da Preparação de Cargas

Regras e histórico completos: memória do gerador `rdo-preparacao-rascunhos` (projeto
`C--Users-GSV-Desktop-Trabalho--sistema-gerador-bm-acumulado`). Ler antes; vale o que está lá se divergir daqui.

Script: `C:\Users\GSV\Desktop\Trabalho\_sistema\whatsapp_coletor\rdo_preparacao.py`
Saída local: `C:\Users\GSV\Desktop\Trabalho\RDOs\Preparação\Dia dd.mm\` (xlsx + PDF)
Drive oficial: `G:\Drives compartilhados\RDO-CONTRATO-4600034471-PREPARAÇÃO-DE-CARGAS\CONTRATO-4600034471-PREPARACAO-DE-CARGAS\RDO - MM-AAAA\Dia dd.mm\`

## Passos

1. **O que falta:** listar o mês no Drive oficial; maior número = último feito. Próximo = +1.
2. **Relatos:** `_sistema\whatsapp_fotos\AAAA-MM-DD\mensagens.jsonl` (grupo com "Prepara"); conferir que o coletor
   está vivo (`whatsapp_coletor\estado.json`, `coletor.log`). Relato chega até 3 dias depois: o intervalo de datas
   tem de ir até a data de ENVIO.
3. **Leitura seca** (demora >2 min, abre o Apontamentos):
   `PYTHONIOENCODING=utf-8 python rdo_preparacao.py dd/mm/aaaa dd/mm/aaaa --numero N --ler`
   Conferir pessoas, horários, sexta 07–16 (8 h), sáb/dom/feriado = tudo HE, avisos "!! também apontado em".
4. **Escrita:** corrigir SEMPRE ortografia das atividades acrescentando pares em `TROCAS` (fica para os próximos).
   Backup antes de editar: `rdo_preparacao.py.bak-ddmm`. Data errada do relato: `DATAS_CORRIGIDAS` (pontual).
   Relato que o parser não lê: reescrever em `RDOs\Preparação\relatos_manuais.jsonl`, ou ajustar o parser se o
   formato vai se repetir.
5. **Gerar:** mesmo comando sem `--ler` (`--so dia|noite` para um turno só). Número já usado no Drive: passar `--numero`.
6. **Conferir PDFs** (pypdf: 1 página, `RDO-GSV-DPR-B-24-<n>`, data) e **copiar** para o Drive com hash SHA-256
   igual; nunca sobrescrever arquivo existente.
7. Registrar o lote na memória `rdo-preparacao-rascunhos` (números, TROCAS novas, próximo número, relatos faltando).

## Equipes (nome do arquivo decide o projeto no extrator)
- Equipe Fixa: Gilmar; nas férias dele (desde 16/11/2026) o Artur → arquivo `- Artur` (sufixo desconhecido = projeto
  padrão = Fixa). O script nomeia pelo Enc do relato.
- Caldeiraria (Gabriel relata, Adalto + Marlon): `- Adalto`, "ATIVIDADES: CALDEIRARIA".
- Noite/Parada: `- Adeilton` / `- André` → projeto PARADA. Turma nova: perguntar o projeto antes de gerar.
- Função: vale a apontada no relato (`CARGO_RELATO`), só na Preparação.

## Não fazer
- Inventar pessoas/horas sem relato real (sem relato = sem RDO; avisar).
- Mexer nos RDOs já assinados/no Drive sem pedido.
