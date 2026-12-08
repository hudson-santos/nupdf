"""Gera o pacote .deb do NuPDF para Zorin OS 18 / Ubuntu 24.04 (amd64).

Roda no Windows ou no Linux, sem ferramentas do Debian:

    venv\\Scripts\\python.exe instalador\\linux\\compilar_deb.py

- usa o python3 do sistema (Ubuntu 24.04: 3.12); as dependências do
  requirements.txt (as mesmas versões fixas do Windows) vêm em /opt/nupdf/lib,
  baixadas pelo pip já na versão Linux (--platform), como o
  compilar_instalador.ps1 faz para o Windows;
- monta o .deb (arquivo "ar" com control.tar.xz e data.tar.xz) com dono root e
  as permissões certas, sem depender do dpkg-deb;
- saída: build\\linux\\nupdf_X.Y.Z_amd64.deb.

Estrutura instalada:
    /opt/nupdf/                     main.py, nupdf/, assets/, cadeias/icp-brasil, lib/
    /usr/bin/nupdf                  lançador
    /usr/share/applications/        nupdf.desktop (abrir) e nupdf-juntar.desktop (juntar)
    /usr/share/icons/hicolor/       ícone (svg + png)
"""

import hashlib
import io
import lzma
import os
import shutil
import subprocess
import sys
import tarfile
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
AQUI = Path(__file__).resolve().parent
SAIDA = RAIZ / "build" / "linux"
PYTHON_LINUX = "3.12"                    # python3 do Ubuntu 24.04 (base do Zorin OS 18)
# glibc 2.39 do Ubuntu 24.04: o pip não deduz as versões anteriores sozinho - todas listadas
PLATAFORMAS = [f"manylinux_2_{v}_x86_64" for v in (39, 38, 35, 34, 31, 28, 27, 24, 17, 5)]
PLATAFORMAS += ["manylinux2014_x86_64", "linux_x86_64"]

# bibliotecas do sistema usadas pelo Qt (PySide6) - todas já vêm no Zorin OS desktop
DEPENDENCIAS = ", ".join([
    "python3 (>= 3.12)", "python3 (<< 3.13)",  # aiohttp, lxml, cffi...: compilados para o 3.12
    "libegl1", "libgl1", "libfontconfig1", "libdbus-1-3", "libxkbcommon0", "libxkbcommon-x11-0",
    "libxcb-cursor0", "libxcb-icccm4", "libxcb-image0", "libxcb-keysyms1", "libxcb-randr0",
    "libxcb-render-util0", "libxcb-shape0", "libxcb-xinerama0", "libxcb-xkb1",
    "libcups2t64 | libcups2", "fontconfig", "xdg-utils",
])

DESCRICAO = """Leitor de PDF com assinatura digital ICP-Brasil
 Abre PDFs na hora, copia qualquer texto com um clique, edita, junta e
 assina digitalmente com certificado A1 (arquivo .pfx), além de validar as
 assinaturas do documento."""


def versao() -> str:
    escopo: dict = {}
    exec((RAIZ / "nupdf" / "versao.py").read_text(encoding="utf-8"), escopo)
    return escopo["VERSAO"]


def bibliotecas(destino: Path):
    """Dependências na versão Linux. Reaproveita o download enquanto o requirements.txt
    não muda (marcador com o hash)."""
    req = RAIZ / "requirements.txt"
    marca = hashlib.sha256(req.read_bytes() + " ".join(PLATAFORMAS).encode() + PYTHON_LINUX.encode()).hexdigest()
    cache = SAIDA / "lib"
    if (cache / ".marca").is_file() and (cache / ".marca").read_text() == marca:
        print("  dependências: reaproveitadas")
    else:
        print("  dependências: baixando (versão Linux)...")
        shutil.rmtree(cache, ignore_errors=True)
        plataformas = [a for p in PLATAFORMAS for a in ("--platform", p)]
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--disable-pip-version-check",
                        "--no-compile", "--target", str(cache), *plataformas,
                        "--python-version", PYTHON_LINUX, "--implementation", "cp",
                        "--only-binary=:all:", "-r", str(req)], check=True)
        shutil.rmtree(cache / "bin", ignore_errors=True)  # scripts de console: não usados
        (cache / ".marca").write_text(marca)
    shutil.copytree(cache, destino, ignore=shutil.ignore_patterns(".marca", "__pycache__"))


def montar(raiz: Path, versao_app: str):
    app = raiz / "opt" / "nupdf"
    app.mkdir(parents=True)
    shutil.copy2(RAIZ / "main.py", app)
    ignorar = shutil.ignore_patterns("__pycache__", ".claude", "*.pyc")
    shutil.copytree(RAIZ / "nupdf", app / "nupdf", ignore=ignorar)
    shutil.copytree(RAIZ / "assets", app / "assets", ignore=ignorar)
    shutil.copy2(RAIZ / "requirements.txt", app)
    bibliotecas(app / "lib")

    # cadeia ICP-Brasil oficial (para validar assinaturas); sem internet é só aviso -
    # dá para baixar depois pelo painel de assinaturas
    sys.path.insert(0, str(RAIZ))
    try:
        from nupdf.assinatura import cadeia_icp
        n = cadeia_icp.atualizar(app / "cadeias" / cadeia_icp.NOME_PASTA)
        print(f"  cadeia ICP-Brasil: {n} certificados")
    except Exception as e:
        print(f"  [AVISO] cadeia ICP-Brasil não baixada: {e}")
        (app / "cadeias").mkdir(exist_ok=True)

    (raiz / "usr" / "bin").mkdir(parents=True)
    shutil.copy2(AQUI / "nupdf", raiz / "usr" / "bin" / "nupdf")
    apps = raiz / "usr" / "share" / "applications"
    apps.mkdir(parents=True)
    for nome in ("nupdf.desktop", "nupdf-juntar.desktop"):
        shutil.copy2(AQUI / nome, apps / nome)
    icones = raiz / "usr" / "share" / "icons" / "hicolor"
    (icones / "scalable" / "apps").mkdir(parents=True)
    shutil.copy2(AQUI / "icones" / "nupdf.svg", icones / "scalable" / "apps" / "nupdf.svg")
    for tam in (256, 512):
        pasta = icones / f"{tam}x{tam}" / "apps"
        pasta.mkdir(parents=True)
        shutil.copy2(AQUI / "icones" / f"nupdf-{tam}.png", pasta / "nupdf.png")


# ---------------------------------------------------------------- empacotamento
_EXECUTAVEIS = ("usr/bin/nupdf",)


def _modo(rel: str, caminho: Path) -> int:
    if caminho.is_dir():
        return 0o755
    if rel in _EXECUTAVEIS or ".so" in caminho.name or "/libexec/" in rel:
        return 0o755
    return 0o644


def _tar_xz(entradas: list[tuple[str, bytes | None, int]]) -> bytes:
    """entradas: (nome, conteúdo ou None para pasta, modo) -> tar.xz com dono root."""
    buf = io.BytesIO()
    agora = int(time.time())
    with tarfile.open(fileobj=buf, mode="w", format=tarfile.GNU_FORMAT) as tar:
        for nome, dados, modo in entradas:
            info = tarfile.TarInfo(nome)
            info.uid = info.gid = 0
            info.uname = info.gname = "root"
            info.mtime = agora
            info.mode = modo
            if dados is None:
                info.type = tarfile.DIRTYPE
                tar.addfile(info)
            else:
                info.size = len(dados)
                tar.addfile(info, io.BytesIO(dados))
    return lzma.compress(buf.getvalue(), preset=6)


def _entradas_dados(raiz: Path) -> tuple[list, int]:
    entradas, total = [("./", None, 0o755)], 0
    for atual, pastas, arquivos in os.walk(raiz):
        pastas.sort()
        base = Path(atual)
        for p in pastas:
            rel = (base / p).relative_to(raiz).as_posix()
            entradas.append((f"./{rel}/", None, 0o755))
        for a in sorted(arquivos):
            caminho = base / a
            rel = caminho.relative_to(raiz).as_posix()
            dados = caminho.read_bytes()
            if rel in _EXECUTAVEIS or rel.endswith(".desktop"):
                dados = dados.replace(b"\r\n", b"\n")  # o checkout no Windows pode trazer CRLF
            total += len(dados)
            entradas.append((f"./{rel}", dados, _modo(rel, caminho)))
    return entradas, total


def _ar(membros: list[tuple[str, bytes]]) -> bytes:
    """Arquivo "ar" (formato do .deb): cabeçalho global + 60 bytes por membro."""
    saida = bytearray(b"!<arch>\n")
    agora = str(int(time.time())).encode()
    for nome, dados in membros:
        cab = (nome.encode().ljust(16) + agora.ljust(12) + b"0".ljust(6) + b"0".ljust(6)
               + b"100644".ljust(8) + str(len(dados)).encode().ljust(10) + b"`\n")
        assert len(cab) == 60
        saida += cab + dados
        if len(dados) % 2:
            saida += b"\n"
    return bytes(saida)


def empacotar(raiz: Path, versao_app: str) -> Path:
    dados, total = _entradas_dados(raiz)
    controle = (f"Package: nupdf\nVersion: {versao_app}\nArchitecture: amd64\n"
                f"Maintainer: NUKT LTDA <https://nupdf.com.br>\nInstalled-Size: {total // 1024 + 1}\n"
                f"Depends: {DEPENDENCIAS}\nSection: utils\nPriority: optional\n"
                f"Homepage: https://nupdf.com.br\nDescription: {DESCRICAO}\n")
    scripts = [("./control", controle.encode(), 0o644)]
    for nome in ("postinst", "prerm"):
        scripts.append((f"./{nome}", (AQUI / nome).read_bytes().replace(b"\r\n", b"\n"), 0o755))
    deb = SAIDA / f"nupdf_{versao_app}_amd64.deb"
    deb.write_bytes(_ar([
        ("debian-binary", b"2.0\n"),
        ("control.tar.xz", _tar_xz([("./", None, 0o755)] + scripts)),
        ("data.tar.xz", _tar_xz(dados)),
    ]))
    return deb


def main() -> int:
    versao_app = versao()
    print(f"NuPDF {versao_app} - pacote .deb (Zorin OS 18 / Ubuntu 24.04)")
    SAIDA.mkdir(parents=True, exist_ok=True)
    raiz = SAIDA / "raiz"
    shutil.rmtree(raiz, ignore_errors=True)
    montar(raiz, versao_app)
    print("  empacotando...")
    deb = empacotar(raiz, versao_app)
    shutil.rmtree(raiz, ignore_errors=True)
    print(f"  {deb} ({deb.stat().st_size / 1024 / 1024:.1f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
