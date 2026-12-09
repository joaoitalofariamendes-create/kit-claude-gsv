"""PDF -> texto/Markdown para o Claude ler gastando menos tokens.

Uso:
  python pdf_md.py ARQ.pdf [--paginas 1-20] [--layout] [--forcar]   -> imprime o caminho do .md
  python pdf_md.py --hook                                            -> hook PreToolUse/Read (JSON no stdin)

Modos:
  linhas (padrão)  rápido (~0,02 s/pág.): remonta cada linha visual pela posição das palavras e
                   separa colunas distantes com " | ". Bom para BM, PQ, RDO, NF, memorial.
  --layout         Markdown com títulos e tabelas (pymupdf4llm). Lento (1 a 5 s/pág.): só quando
                   a estrutura de títulos/tabela importar.

O .md vai para o cache (~/.claude/cache/pdf-md), nunca ao lado do PDF (fonte somente leitura).
Cache por caminho+tamanho+data do PDF+páginas+modo. Páginas sem texto (escaneadas/desenho) são
listadas no cabeçalho para serem lidas como imagem (Read com pages).
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time
from pathlib import Path

CACHE = Path(os.environ.get("PDF_MD_CACHE", Path.home() / ".claude" / "cache" / "pdf-md"))
VERSAO = "2"
MIN_CHARS_PAGINA = 25  # abaixo disso a página conta como sem texto (escaneada/desenho)
LIMITE_HOOK_PAGINAS = 600  # mais páginas que isso de uma vez: o hook deixa passar
JANELA_INSISTIR = 600  # s: o mesmo Read repetido nesse prazo passa (pedido da imagem)


def _chave(pdf: Path, extra: str) -> str:
    st = pdf.stat()
    base = f"{VERSAO}|{pdf.resolve()}|{st.st_size}|{int(st.st_mtime)}|{extra}"
    return hashlib.sha1(base.encode("utf-8", "replace")).hexdigest()[:16]


def _faixa(txt: str | None, total: int) -> list[int]:
    if not txt:
        return list(range(total))
    out: list[int] = []
    for parte in str(txt).split(","):
        parte = parte.strip()
        if "-" in parte:
            a, b = parte.split("-", 1)
            out.extend(range(int(a) - 1, min(int(b), total)))
        elif parte:
            out.append(int(parte) - 1)
    vistos, res = set(), []
    for p in out:
        if 0 <= p < total and p not in vistos:
            vistos.add(p)
            res.append(p)
    return res


def _compactar(nums: list[int]) -> str:
    if not nums:
        return ""
    faixas, ini, ant = [], nums[0], nums[0]
    for n in nums[1:]:
        if n == ant + 1:
            ant = n
            continue
        faixas.append(f"{ini}" if ini == ant else f"{ini}-{ant}")
        ini = ant = n
    faixas.append(f"{ini}" if ini == ant else f"{ini}-{ant}")
    return ",".join(faixas)


def pagina_linhas(page, tol: float = 3.0, gap_fator: float = 1.2) -> str:
    """Texto da página em linhas visuais; colunas distantes separadas por ' | '."""
    words = page.get_text("words")  # x0, y0, x1, y1, palavra, bloco, linha, nº
    if not words:
        return ""
    words.sort(key=lambda w: ((w[1] + w[3]) / 2, w[0]))
    linhas, atual, y_ref = [], [], None
    for w in words:
        yc = (w[1] + w[3]) / 2
        if y_ref is None or abs(yc - y_ref) <= tol:
            atual.append(w)
            y_ref = yc if y_ref is None else (y_ref * (len(atual) - 1) + yc) / len(atual)
        else:
            linhas.append(atual)
            atual, y_ref = [w], yc
    if atual:
        linhas.append(atual)
    out = []
    for ln in linhas:
        ln.sort(key=lambda w: w[0])
        partes, ant = [], None
        for w in ln:
            if ant is not None:
                h = max(w[3] - w[1], 1)
                partes.append(" | " if w[0] - ant[2] > h * gap_fator else " ")
            partes.append(w[4])
            ant = w
        out.append("".join(partes))
    return "\n".join(out)


def _silenciar(pymupdf) -> None:
    try:
        pymupdf.TOOLS.mupdf_display_errors(False)
        pymupdf.TOOLS.mupdf_display_warnings(False)
    except Exception:
        pass


def converter(pdf: Path, paginas: str | None = None, layout: bool = False, forcar: bool = False) -> tuple[Path, dict]:
    import pymupdf  # import tardio: o hook só paga quando é PDF

    _silenciar(pymupdf)
    CACHE.mkdir(parents=True, exist_ok=True)
    modo = "layout" if layout else "linhas"
    sufixo = "" if not paginas else "_p" + str(paginas).replace(",", "_").replace("-", "a")
    destino = CACHE / f"{pdf.stem[:60]}_{_chave(pdf, (paginas or '') + modo)}{sufixo}{'_layout' if layout else ''}.md"
    meta_arq = destino.with_suffix(".json")
    if destino.exists() and meta_arq.exists() and not forcar:
        return destino, json.loads(meta_arq.read_text(encoding="utf-8"))

    t0 = time.time()
    with pymupdf.open(str(pdf)) as doc:
        total = doc.page_count
        sel = _faixa(paginas, total)
        textos = {i: pagina_linhas(doc[i]) for i in sel}
    sem_texto = [i + 1 for i in sel if len(textos[i].strip()) < MIN_CHARS_PAGINA]
    com_texto = [i for i in sel if (i + 1) not in sem_texto]

    if layout and com_texto:
        import pymupdf4llm

        try:
            corpo = pymupdf4llm.to_markdown(str(pdf), pages=com_texto, show_progress=False, use_ocr=False)
        except TypeError:  # versão sem use_ocr
            corpo = pymupdf4llm.to_markdown(str(pdf), pages=com_texto, show_progress=False)
    else:
        blocos = []
        for i in sel:
            if (i + 1) in sem_texto:
                blocos.append(f"## Pág. {i + 1}\n(sem texto: ler como imagem)")
            else:
                blocos.append(f"## Pág. {i + 1}\n{textos[i]}")
        corpo = "\n\n".join(blocos)

    meta = {
        "pdf": str(pdf.resolve()),
        "modo": modo,
        "paginas_total": total,
        "paginas_convertidas": len(sel),
        "sem_texto": sem_texto,
        "chars_md": len(corpo),
        "segundos": round(time.time() - t0, 2),
    }
    cab = [f"<!-- pdf-md ({modo}): {meta['pdf']} | {total} pág. | convertidas {_compactar([i + 1 for i in sel])} -->"]
    if not layout:
        cab.append("<!-- cada linha = uma linha visual do PDF; ' | ' separa colunas distantes -->")
    if sem_texto:
        cab.append(f"<!-- páginas sem texto (ler como imagem com Read pages=): {_compactar(sem_texto)} -->")
    tmp = destino.with_suffix(".tmp")
    tmp.write_text("\n".join(cab) + "\n\n" + corpo + "\n", encoding="utf-8")
    tmp.replace(destino)
    meta_arq.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    return destino, meta


def _marca(pdf: Path, paginas: str | None) -> Path:
    base = f"{pdf.resolve()}|{paginas or 'tudo'}"
    return CACHE / "insistir" / (hashlib.sha1(base.encode("utf-8", "replace")).hexdigest()[:16] + ".txt")


def _hook() -> int:
    """PreToolUse/Read em .pdf: converte (o PDF todo ou só as 'pages' pedidas) e nega, apontando o .md.

    O mesmo Read repetido em até JANELA_INSISTIR s passa: é como o Claude pede a imagem da página.
    Páginas todas sem texto passam direto (só dá para ler como imagem).
    Qualquer erro ou caso fora do padrão = o Read segue normal (falha aberta).
    """
    try:
        dados = json.load(sys.stdin)
        ti = dados.get("tool_input") or {}
        caminho = ti.get("file_path") or ""
        if not caminho.lower().endswith(".pdf") or os.environ.get("PDF_MD_DESLIGADO") == "1":
            return 0
        pdf = Path(caminho)
        if not pdf.is_file():
            return 0
        paginas = str(ti.get("pages") or "").strip() or None
        marca = _marca(pdf, paginas)
        if marca.exists() and time.time() - marca.stat().st_mtime < JANELA_INSISTIR:
            marca.unlink(missing_ok=True)
            return 0  # segunda tentativa igual: o Claude quer a imagem
        # stdout do hook tem de ser só o JSON: avisos do MuPDF (nível C) vão para o nada
        sys.stdout.flush()
        fd_salvo = os.dup(1)
        nulo = os.open(os.devnull, os.O_WRONLY)
        os.dup2(nulo, 1)
        try:
            import pymupdf

            _silenciar(pymupdf)
            with pymupdf.open(str(pdf)) as d:
                total = d.page_count
            n_sel = len(_faixa(paginas, total))
            if n_sel == 0 or n_sel > LIMITE_HOOK_PAGINAS:
                return 0
            destino, meta = converter(pdf, paginas)
        finally:
            sys.stdout.flush()
            os.dup2(fd_salvo, 1)
            os.close(fd_salvo)
            os.close(nulo)
        if len(meta["sem_texto"]) == meta["paginas_convertidas"]:
            return 0  # nada de texto: a imagem é o único jeito
        marca.parent.mkdir(parents=True, exist_ok=True)
        marca.write_text("1", encoding="utf-8")
        trecho = f"págs. {paginas} de {total}" if paginas else f"{total} pág."
        motivo = (
            f"pdf-md: PDF convertido em texto para economizar tokens. Leia este arquivo em vez do PDF: "
            f"{destino} ({trecho}, {meta['chars_md']} caracteres; grande → Read com offset/limit ou Grep nele). "
            "Cada linha = linha visual do PDF; ' | ' separa colunas. Número crítico de tabela → conferir "
            "na planilha de origem ou na imagem da página."
        )
        if meta["sem_texto"]:
            motivo += f" Páginas sem texto (ler como imagem com Read pages=): {_compactar(meta['sem_texto'])}."
        motivo += (
            f" Precisa do visual (foto, carimbo, assinatura, desenho)? Repita exatamente o mesmo Read em até "
            f"{JANELA_INSISTIR // 60} min que ele passa."
        )
        print(
            json.dumps(
                {
                    "hookSpecificOutput": {
                        "hookEventName": "PreToolUse",
                        "permissionDecision": "deny",
                        "permissionDecisionReason": motivo,
                    }
                },
                ensure_ascii=False,
            )
        )
        return 0
    except Exception as e:
        if os.environ.get("PDF_MD_DEBUG") == "1":
            print(f"pdf-md hook erro: {e!r}", file=sys.stderr)
        return 0


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    args = sys.argv[1:]
    if args[:1] == ["--hook"]:
        return _hook()
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    pdf = Path(args[0])
    paginas = args[args.index("--paginas") + 1] if "--paginas" in args else None
    destino, meta = converter(pdf, paginas, layout="--layout" in args, forcar="--forcar" in args)
    print(destino)
    print(json.dumps(meta, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
