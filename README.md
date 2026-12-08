# NuPDF

Leitor de PDF leve para uso corporativo interno: **ler**, **copiar dados** e
**assinar digitalmente no padrão ICP-Brasil** - sem o peso do Adobe Reader.

Site e download (Windows e Linux): https://nupdf.com.br

## Funcionalidades

- **Leitura**: abas, miniaturas, zoom (Ctrl + roda), ajuste à largura/página,
  rotação, modo mão, busca (Ctrl+F), impressão, recentes,
  arrastar e soltar. Instância única (PDFs do Explorer abrem em abas).
- **Copiar dados**: seleção de texto em ordem visual (duplo clique = palavra,
  triplo = linha, Alt+arrastar = retângulo), Ctrl+C e menu de contexto.
- **Propriedades do documento**: painel com os metadados do PDF (título,
  autor, assunto, palavras-chave, aplicativo de criação, datas, versão,
  tamanho da página e proteção).
- **Assinatura digital**: PAdES (ETSI.CAdES.detached, SHA-256) com um dos
  **certificados ICP-Brasil instalados no Windows** (escolhido numa lista com
  busca; a chave privada não sai do Windows, que pede a senha/PIN quando o
  certificado é protegido), visível (desenhada na página) ou invisível,
  carimbo de tempo opcional. Assinaturas anteriores são preservadas
  (atualização incremental).
- **Validação**: painel de assinaturas mostra integridade, cobertura e cadeia
  de confiança. A cadeia oficial ICP-Brasil (pacote do ITI) é baixada na
  instalação e pode ser atualizada no painel ("Atualizar Cadeia ICP-Brasil");
  ACs intermediárias que faltarem são buscadas pela internet. Para outras
  cadeias, "Confiar nesta Cadeia" no cartão da assinatura (como no Adobe), ou
  coloque os certificados (.cer/.crt) em `%APPDATA%\NuPDF\cadeias`.

## Instalação (usuários)

Execute o `Instalador.exe` (ou `Instalador.bat`). Instala em `C:\NuPDF` sem
pedir administrador, cria atalho na Área de Trabalho e no Menu Iniciar e
registra o NuPDF em "Abrir com" para .pdf. Não precisa de Python na máquina: ele
vem embutido no próprio NuPDF (`C:\NuPDF\python`), com todas as dependências - a
instalação não baixa nada. Para torná-lo o leitor padrão:
botão direito num PDF → Abrir com → NuPDF → "Sempre usar este aplicativo".

Para desinstalar: Configurações → Aplicativos → Aplicativos instalados (ou
Painel de Controle → Programas e Recursos) → **NuPDF** → Desinstalar. Remove
a pasta `C:\NuPDF`, os atalhos e o registro em "Abrir com"; as preferências
do usuário (`%APPDATA%\NuPDF`) são mantidas.

### Linux (Zorin OS 18 / Ubuntu 24.04)

Pacote `nupdf_X.Y.Z_amd64.deb`: dois cliques (Software do Zorin) ou
`sudo apt install ./nupdf_X.Y.Z_amd64.deb`. Instala em `/opt/nupdf`, com o
comando `nupdf`, o NuPDF no menu e em "Abrir com" para PDF, e "Juntar PDFs com
NuPDF" em "Abrir com outro aplicativo" (com vários PDFs selecionados). Usa o
Python do sistema (3.12); as dependências vêm no próprio pacote. Preferências em
`~/.config/NuPDF`. No Linux a assinatura usa o certificado A1 em arquivo
(`.pfx`/`.p12`) com a senha; não há Impressora NuPDF (o sistema já imprime em
PDF). Para remover: `sudo apt remove nupdf`.

Download da última versão: `https://arquivos.nukt.com.br/atualizacoes/nupdf/nupdf_amd64.deb`.
Atualização: o NuPDF baixa a versão nova sozinho e mostra o aviso no topo; ao
clicar, o sistema pede a senha e o NuPDF é reaberto já atualizado.

## Desenvolvimento

```
py -3.14 -m venv venv
venv\Scripts\python.exe -m pip install -r requirements.txt
venv\Scripts\python.exe main.py            # ou NuPDF.bat
venv\Scripts\python.exe verificar.py       # verificação de integridade
```

Tecnologias: PySide6 (Qt), PyMuPDF, pyHanko, cryptography.
Release: ver `CLAUDE.md`. O `Instalador.exe` é compilado localmente e publicado no
Cloudflare R2 (`https://arquivos.nukt.com.br/atualizacoes/nupdf/`, com o
`versao.json` lido pela atualização automática) por
`powershell -ExecutionPolicy Bypass -File instalador\publicar.ps1`; o commit
`Versão - [X.Y.Z]` só cria a Release no GitHub. O `Instalador.exe` é a janela de instalação própria
(`instalador/Setup.cs`) com o motor do Inno Setup (`Instalador.iss`) embutido;
para gerar localmente: `powershell -ExecutionPolicy Bypass -File instalador\compilar_instalador.ps1`.
Pacote Linux (gerado no próprio Windows, sem ferramentas do Debian):
`venv\Scripts\python.exe instalador\linux\compilar_deb.py` → `build\linux\nupdf_X.Y.Z_amd64.deb`.
