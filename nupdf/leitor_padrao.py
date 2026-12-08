"""Leitor de PDF padrão do Windows: verifica se é o NuPDF e ajuda a torná-lo padrão.

O Windows 10/11 não deixa um programa se declarar padrão sozinho (a escolha
fica protegida por um hash que só o próprio Windows gera) e bloqueia até a
janela "Abrir com" chamada por um programa ("Para alterar os aplicativos
padrão, vá para Configurações..."). O caminho aceito é a página do NuPDF em
Configurações > Aplicativos > Aplicativos padrão, onde o usuário clica em
"Definir padrão" - no Windows 11. No Windows 10 essa página não existe (o link
cai na lista geral e o usuário teria de procurar ".pdf" em "por tipo de
arquivo"); lá o NuPDF abre a janela do sistema "Como você deseja abrir este
arquivo?" (SHOpenWithDialog), com o NuPDF na lista e a caixa "Sempre usar este
aplicativo" - a escolha é gravada pelo próprio Windows. Se ela não resolver, o
botão passa a abrir as Configurações.

No Linux (Zorin OS/Ubuntu) é simples: o padrão é o arquivo nupdf.desktop
(instalado pelo pacote .deb) e o próprio NuPDF o define pelo xdg-mime.
"""

import ctypes
import os
import subprocess
import sys
from pathlib import Path

from PySide6.QtCore import QEvent, Qt, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QDialog, QHBoxLayout, QLabel, QPushButton, QVBoxLayout

PROGID = "NuPDF.Documento"  # ver instalar.ps1
PROGIDS_NUPDF = {PROGID.lower(), "applications\\nupdf.exe"}
_CAPACIDADES = "Software\\NuPDF\\Capabilities"

_ASSOCSTR_EXECUTABLE = 2
_ASSOCSTR_FRIENDLYAPPNAME = 4
_ASSOCSTR_PROGID = 20
DESKTOP = "nupdf.desktop"  # Linux: atalho do NuPDF instalado pelo pacote .deb


def _assoc(tipo: int) -> str:
    """Associação EFETIVA de .pdf para o usuário (considera UserChoice/UserChoiceLatest)."""
    try:
        n = wintypes.DWORD(1024)
        buf = ctypes.create_unicode_buffer(n.value)
        if ctypes.windll.shlwapi.AssocQueryStringW(0, tipo, ".pdf", None, buf, ctypes.byref(n)) == 0:
            return buf.value
    except Exception:
        pass
    return ""


def _xdg_mime(*args: str) -> str:
    try:
        return subprocess.run(["xdg-mime", *args], capture_output=True, text=True, timeout=5).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def _desktop_instalado() -> bool:
    """Linux: o nupdf.desktop existe em alguma pasta de aplicativos (XDG)."""
    pastas = [os.environ.get("XDG_DATA_HOME") or str(Path.home() / ".local" / "share")]
    pastas += (os.environ.get("XDG_DATA_DIRS") or "/usr/local/share:/usr/share").split(":")
    return any((Path(p) / "applications" / DESKTOP).is_file() for p in pastas if p)


def definir_padrao_linux() -> bool:
    """Linux: grava o NuPDF como padrão para PDF (mimeapps.list do usuário)."""
    _xdg_mime("default", DESKTOP, "application/pdf")
    return e_padrao() is True


def e_padrao() -> bool | None:
    """True/False; None quando não dá para saber (Linux sem o NuPDF instalado, outro sistema)."""
    if sys.platform.startswith("linux"):
        return _xdg_mime("query", "default", "application/pdf") == DESKTOP if _desktop_instalado() else None
    if sys.platform != "win32":
        return None
    if _assoc(_ASSOCSTR_PROGID).lower() in PROGIDS_NUPDF:
        return True
    return os.path.basename(_assoc(_ASSOCSTR_EXECUTABLE)).lower() == "nupdf.exe"


def leitor_atual() -> str:
    """Nome amigável do leitor de PDF padrão atual (vazio se nenhum)."""
    if sys.platform != "win32":
        return _xdg_mime("query", "default", "application/pdf").removesuffix(".desktop")
    return _assoc(_ASSOCSTR_FRIENDLYAPPNAME)


def registrar_nas_configuracoes() -> bool:
    """Garante a página do NuPDF em "Aplicativos padrão" (HKCU, sem admin). O
    instalar.ps1 já faz isso; aqui cobre instalações anteriores a ele."""
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Software\\Classes\\" + PROGID):
            pass  # só registra se o "Abrir com" do NuPDF existir (NuPDF instalado)
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, _CAPACIDADES) as k:
            winreg.SetValueEx(k, "ApplicationName", 0, winreg.REG_SZ, "NuPDF")
            winreg.SetValueEx(k, "ApplicationDescription", 0, winreg.REG_SZ,
                              "Leitor de PDF com assinatura digital ICP-Brasil")
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, _CAPACIDADES + "\\FileAssociations") as k:
            winreg.SetValueEx(k, ".pdf", 0, winreg.REG_SZ, PROGID)
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, "Software\\RegisteredApplications") as k:
            winreg.SetValueEx(k, "NuPDF", 0, winreg.REG_SZ, _CAPACIDADES)
        return True
    except OSError:
        return False


def windows_10() -> bool:
    """Windows 10 (ou anterior): build abaixo de 22000 (o Windows 11 também se diz "10.0")."""
    try:
        return sys.platform == "win32" and sys.getwindowsversion().build < 22000
    except Exception:
        return False


if sys.platform == "win32":
    from ctypes import wintypes

    class _OPENASINFO(ctypes.Structure):
        _fields_ = [("pcszFile", wintypes.LPCWSTR), ("pcszClass", wintypes.LPCWSTR),
                    ("oaifInFlags", ctypes.c_int)]


_OAIF_ALLOW_REGISTRATION = 0x01  # mostra a caixa "Sempre usar este aplicativo..."
_OAIF_REGISTER_EXT = 0x02        # grava a escolha (sem abrir o arquivo)


def abrir_com_do_windows(hwnd: int = 0) -> bool:
    """Janela "Como você deseja abrir este arquivo?" para .pdf (Windows 10). Usa um
    PDF vazio temporário só para o Windows saber a extensão; nada é aberto.
    False se a janela não pôde ser mostrada."""
    import tempfile
    try:
        registrar_nas_configuracoes()
        exemplo = os.path.join(tempfile.gettempdir(), "NuPDF.pdf")
        if not os.path.isfile(exemplo):
            with open(exemplo, "wb") as f:
                f.write(b"%PDF-1.4\n%%EOF\n")
        info = _OPENASINFO(exemplo, None, _OAIF_ALLOW_REGISTRATION | _OAIF_REGISTER_EXT)
        shell32 = ctypes.windll.shell32
        shell32.SHOpenWithDialog.argtypes = [wintypes.HWND, ctypes.POINTER(_OPENASINFO)]
        shell32.SHOpenWithDialog.restype = ctypes.c_long
        hr = shell32.SHOpenWithDialog(hwnd or None, ctypes.byref(info))
        # S_OK; cancelar devolve HRESULT_FROM_WIN32(ERROR_CANCELLED) - a janela apareceu
        return hr in (0, ctypes.c_long(0x800704C7).value)
    except (OSError, AttributeError):
        return False


def abrir_configuracoes():
    """Abre a página do NuPDF em Aplicativos padrão (ou a lista geral, se não registrado)."""
    url = ("ms-settings:defaultapps?registeredAppUser=NuPDF" if registrar_nas_configuracoes() and not windows_10()
           else "ms-settings:defaultapps")
    QDesktopServices.openUrl(QUrl(url))


class DialogoLeitorPadrao(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Leitor de PDF Padrão")
        self.setMinimumWidth(500)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(20, 18, 20, 18)
        lay.setSpacing(12)
        titulo = QLabel("Tornar o NuPDF o Leitor de PDF Padrão")
        titulo.setStyleSheet("font-size: 17px; font-weight: 700;")
        lay.addWidget(titulo)

        atual = leitor_atual()
        agora = f"Hoje os arquivos PDF abrem no <b>{atual}</b>. " if atual and atual != "NuPDF" else ""
        self._win10 = windows_10()
        self._linux = sys.platform != "win32"
        if self._linux:
            explicacao = "Clique em <b>Definir como Padrão</b>: os arquivos PDF passam a abrir no NuPDF."
        elif self._win10:
            explicacao = ("Clique em <b>Definir como Padrão</b>, escolha <b>NuPDF</b> na janela do Windows, "
                          "marque <b>Sempre usar este aplicativo para abrir arquivos .pdf</b> e clique em <b>OK</b>.")
        else:
            explicacao = ("Clique em <b>Definir como Padrão</b>: as Configurações do Windows vão "
                          "abrir na página do NuPDF - lá, clique em <b>Definir padrão</b>.")
        texto = QLabel(agora + explicacao)
        texto.setWordWrap(True)
        texto.setTextFormat(Qt.RichText)
        lay.addWidget(texto)

        self.pendente = QLabel("O NuPDF ainda não é o leitor padrão. Nas Configurações do Windows, "
                               "clique em \"Definir padrão\" na página do NuPDF.")
        self._tentou_abrir_com = False
        self.pendente.setObjectName("statusAviso")
        self.pendente.setWordWrap(True)
        self.pendente.hide()
        lay.addWidget(self.pendente)

        botoes = QHBoxLayout()
        botoes.addStretch(1)
        agora_nao = QPushButton("Agora Não")
        agora_nao.setObjectName("fechar")  # cinza escuro, mesmo visual do "Fechar"
        agora_nao.setCursor(Qt.PointingHandCursor)
        agora_nao.clicked.connect(self.reject)
        self.ok = QPushButton("Definir como Padrão")
        self.ok.setObjectName("primario")
        self.ok.setCursor(Qt.PointingHandCursor)
        self.ok.setDefault(True)
        self.ok.clicked.connect(self._definir)
        botoes.addWidget(agora_nao)
        botoes.addWidget(self.ok)
        lay.addLayout(botoes)
        self._abriu_configuracoes = False

    def _definir(self):
        if self._linux:
            if definir_padrao_linux():
                self.accept()
            else:
                self.pendente.setText("Não foi possível definir o NuPDF como leitor padrão. Clique com o "
                                      "botão direito num PDF > Propriedades > Abrir com > NuPDF > Definir "
                                      "como padrão.")
                self.pendente.show()
            return
        if self._win10 and not self._tentou_abrir_com:
            self._tentou_abrir_com = True
            if abrir_com_do_windows(int(self.winId())):
                if e_padrao():
                    self.accept()
                    return
                # não marcou "Sempre usar" (ou o Windows não gravou): segunda tentativa
                # pelas Configurações, procurando .pdf em "por tipo de arquivo"
                self.pendente.setText("O NuPDF ainda não é o leitor padrão. Clique em \"Definir como "
                                      "Padrão\" de novo para escolher pelas Configurações do Windows "
                                      "(\"Escolher aplicativos padrão por tipo de arquivo\" > .pdf).")
                self.pendente.show()
                return
        self._abriu_configuracoes = True
        abrir_configuracoes()

    def changeEvent(self, e):
        # ao voltar das Configurações: fecha se já virou padrão, senão orienta
        if (e.type() == QEvent.ActivationChange and self.isActiveWindow()
                and self._abriu_configuracoes):
            if e_padrao():
                self.accept()
            else:
                self.pendente.show()
        super().changeEvent(e)
