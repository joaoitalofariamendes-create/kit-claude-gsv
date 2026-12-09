"""Mescla o kit na configuração do Claude Code deste PC, sem apagar o que já existe.

- settings.json: põe o hook do RTK (PreToolUse/Bash) e o do PDF (pdf-md, PreToolUse/Read) se faltarem.
  Guarda cópia antes de mudar.
- CLAUDE.md: troca (ou acrescenta) só o bloco entre os marcadores do kit; o resto do arquivo fica igual.

uso: python mesclar_config.py <pasta .claude> <pasta do kit>   (rodar com o Python que tem o pymupdf)
"""
import datetime
import importlib.util
import json
import pathlib
import shutil
import sys

INICIO = "<!-- kit-claude-gsv:inicio (não editar à mão: o instalador reescreve este bloco) -->"
FIM = "<!-- kit-claude-gsv:fim -->"
HOOK_RTK = {"type": "command", "command": "rtk hook claude"}
HOOK_PDF = {"type": "command", "command": "", "timeout": 120, "statusMessage": "pdf-md: convertendo PDF"}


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


def comando_pdf_md(claude: pathlib.Path) -> str:
    """Comando do hook pdf-md com o Python que roda este script (o mesmo que tem o pymupdf)."""
    py = pathlib.Path(sys.executable).as_posix()
    script = (claude / "skills" / "pdf-md" / "pdf_md.py").as_posix()
    # sem aspas no início funciona em bash e PowerShell; com espaço no caminho precisa de aspas
    # (o Claude Code roda o hook no bash do Git, que o instalador põe)
    py = f'"{py}"' if " " in py else py
    return f'{py} "{script}" --hook'


def mesclar_hook_pdf_md(claude: pathlib.Path) -> str:
    arq = claude / "settings.json"
    if not (claude / "skills" / "pdf-md" / "pdf_md.py").exists():
        return "settings.json: skill pdf-md não copiada; hook do PDF não adicionado"
    if importlib.util.find_spec("pymupdf") is None:
        return "settings.json: pymupdf não instalado; hook do PDF não adicionado (rode o instalador de novo)"
    dados = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
    if not isinstance(dados, dict):
        raise SystemExit(f"{arq} não é um objeto JSON; corrija à mão antes de rodar de novo.")
    cmd = comando_pdf_md(claude)
    pre = dados.setdefault("hooks", {}).setdefault("PreToolUse", [])
    for regra in pre:
        for h in regra.get("hooks", []):
            if "pdf_md.py" in h.get("command", ""):
                if h["command"] == cmd:
                    return "settings.json: hook do PDF (pdf-md) já existia"
                copia_seguranca(arq)
                h["command"] = cmd
                arq.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                return "settings.json: hook do PDF (pdf-md) atualizado"
    copia_seguranca(arq)
    pre.append({"matcher": "Read", "hooks": [dict(HOOK_PDF, command=cmd)]})
    arq.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return "settings.json: hook do PDF (pdf-md) adicionado"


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
    print(mesclar_hook_pdf_md(claude))
    print(mesclar_claude_md(claude, kit))


if __name__ == "__main__":
    main()
