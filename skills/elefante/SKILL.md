---
name: elefante
description: Atalho para conversar e planejar uma ideia com revisores independentes (plugin EGM, Elefante e Peixinho-dourado). Use quando o usuário disser "vamos conversar, Elefante", "Elefante", "/elefante", "quero planejar uma ideia" ou "revisa isso com o Elefante".
---

# Elefante (atalho do plugin EGM)

O argumento ou a frase do usuário é a ideia a explorar. Se não houver ideia, pergunte qual é, numa pergunta só.

1. Localize a skill do plugin: `~/.claude/plugins/cache/egm/egm/*/skills/egm-brainstorm/SKILL.md` (use a versão mais nova da pasta).
   Se não existir, avise que o plugin `egm@egm` não está instalado e pare.
2. Leia essa SKILL.md e siga-a como se tivesse sido chamada com `/egm:egm-brainstorm <ideia>`.
   O texto dela manda ler `${CLAUDE_PLUGIN_ROOT}/docs/claude.md` antes: `CLAUDE_PLUGIN_ROOT` = a pasta da versão achada no passo 1.
3. Os revisores ("peixinhos-dourados") devem ser subagentes novos, sem o histórico da conversa. Se não for possível criar subagentes, pare e avise.

Depois do brainstorm, ofereça os próximos passos em uma linha: rascunhar (`/egm:egm-draft`), revisar (`/egm:egm-review <arquivo>`).
Fale com o usuário em português simples e curto; não cite caminhos internos do plugin.
