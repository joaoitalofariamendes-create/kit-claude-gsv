"""Mescla o kit na configuração do Claude Code deste PC, sem apagar o que já existe.

- settings.json: põe o hook do RTK (PreToolUse/Bash) se faltar. Guarda cópia antes de mudar.
- CLAUDE.md: troca (ou acrescenta) só o bloco entre os marcadores do kit; o resto do arquivo fica igual.

uso: python mesclar_config.py <pasta .claude> <pasta do kit>
"""
import datetime
import json
import pathlib
import shutil
import sys

INICIO = "<!-- kit-claude-gsv:inicio (não editar à mão: o instalador reescreve este bloco) -->"
FIM = "<!-- kit-claude-gsv:fim -->"
HOOK_RTK = {"type": "command", "command": "rtk hook claude"}


def copia_seguranca(arq: pathlib.Path) -> None:
    if arq.exists():
        carimbo = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        shutil.copy2(arq, arq.with_name(f"{arq.name}.bak-kit-{carimbo}"))


def mesclar_settings(claude: pathlib.Path) -> str:
    arq = claude / "settings.json"
    dados = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
    if not isinstance(dados, dict):
        raise SystemExit(f"{arq} não é um objeto JSON; corrija à mão antes de rodar de novo.")
    if not shutil.which("rtk"):
        return "settings.json: rtk não instalado; hook não adicionado (rode o instalador de novo depois de instalar o rtk)"
    pre = dados.setdefault("hooks", {}).setdefault("PreToolUse", [])
    for regra in pre:
        if any(h.get("command") == HOOK_RTK["command"] for h in regra.get("hooks", [])):
            return "settings.json: hook do RTK já existia"
    copia_seguranca(arq)
    pre.append({"matcher": "Bash", "hooks": [HOOK_RTK]})
    arq.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return "settings.json: hook do RTK adicionado"


def mesclar_claude_md(claude: pathlib.Path, kit: pathlib.Path) -> str:
    arq = claude / "CLAUDE.md"
    bloco = (kit / "config" / "CLAUDE_bloco.md").read_text(encoding="utf-8").strip()
    novo_bloco = f"{INICIO}\n{bloco}\n{FIM}"
    atual = arq.read_text(encoding="utf-8") if arq.exists() else ""
    if INICIO in atual and FIM in atual:
        antes, resto = atual.split(INICIO, 1)
        _, depois = resto.split(FIM, 1)
        novo = antes + novo_bloco + depois
    else:
        novo = (atual.rstrip() + "\n\n" if atual.strip() else "") + novo_bloco + "\n"
    if novo == atual:
        return "CLAUDE.md: bloco do kit já atualizado"
    copia_seguranca(arq)
    arq.write_text(novo, encoding="utf-8")
    return "CLAUDE.md: bloco do kit gravado"


def main() -> None:
    claude, kit = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    claude.mkdir(parents=True, exist_ok=True)
    shutil.copy2(kit / "config" / "RTK.md", claude / "RTK.md")
    print(mesclar_settings(claude))
    print(mesclar_claude_md(claude, kit))


if __name__ == "__main__":
    main()
