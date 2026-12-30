# Changelog

## [1.27.8] - 2026-12-30

### Changed
- Painel Assinaturas Digitais: removido o texto "Documento Modificado Após Assinatura.". Os
  avisos de assinatura inválida (conteúdo assinado adulterado) e de cadeia não reconhecida
  continuam.

## [1.27.7] - 2026-12-29

### Fixed
- F11: ao sair da tela cheia, a janela volta como estava antes - maximizada continua
  maximizada, em vez de voltar em tamanho normal.

## [1.27.6] - 2026-12-29

### Fixed
- Abrir outro PDF (ou "Juntar PDFs com NuPDF") com o NuPDF minimizado: a janela volta como
  estava antes de minimizar - maximizada continua maximizada, em vez de voltar em tamanho normal.

## [1.27.5] - 2026-12-22

### Changed
- Painel Assinaturas Digitais: removido o texto "Alterações Permitidas Após Assinatura.", que
  aparecia quando o PDF recebia outra assinatura. Os avisos de documento modificado, cadeia não
  reconhecida e assinatura inválida continuam.

## [1.27.4] - 2026-12-15

### Changed
- Imagens da listagem na Microsoft Store (pasta ms/) geradas de novo com a interface atual
  (sem tema escuro, "Sobre" e editores).

## [1.27.3] - 2026-12-15

### Removed
- Editor de PDF (Beta): saíram o painel e as ferramentas Remover Área, Remover Texto
  Selecionado, Inserir Texto, Substituir Texto Selecionado e Localizar/Substituir Todos.
- Editor de Metadados: saiu o painel de edição de título, autor, assunto, palavras-chave,
  aplicativo e produtor - os metadados continuam visíveis no painel Propriedades.

## [1.27.2] - 2026-12-10

### Changed
- Removidos o botão "Sobre o NuPDF" da barra superior e a janela "Sobre" - a versão continua
  no título da janela.

## [1.27.1] - 2026-12-08

### Changed
- Site (https://nupdf.com.br): botão "Baixar para Linux" ao lado do "Baixar para Windows" e
  textos que citam o Linux (certificado A1 ou A3 no Windows, A1 no Linux).
- README com o link do site.

## [1.27.0] - 2026-12-08

### Added
- Versão para Linux (Zorin OS 18 / Ubuntu 24.04): pacote nupdf_X.Y.Z_amd64.deb, que instala o
  NuPDF em /opt/nupdf, no menu de aplicativos e em "Abrir com" para PDF, com "Juntar PDFs com
  NuPDF" para vários PDFs selecionados. Download em
  https://arquivos.nukt.com.br/atualizacoes/nupdf/nupdf_amd64.deb.
- Linux: assinatura digital com certificado A1 em arquivo (.pfx/.p12) e a senha, que não é
  gravada; a cadeia ICP-Brasil vai embutida na assinatura, como no Windows.
- Linux: atualização automática - o NuPDF baixa a versão nova sozinho e, ao clicar no aviso,
  o sistema pede a senha e o NuPDF é reaberto já atualizado.

### Changed
- Publicação de cada versão também gera e envia o pacote .deb ao Cloudflare R2 (bloco "linux"
  no versao.json, ignorado pelo NuPDF do Windows).

## [1.26.5] - 2026-12-07

### Changed
- Salvar com alterações pendentes (página excluída, girada ou reordenada, destaques, edições do
  Editor de PDF): pergunta antes, como na assinatura, entre "Atualizar PDF Atual" (grava no
  próprio arquivo) e "Salvar uma Cópia" (escolhe outro arquivo). Sem alterações, continua
  abrindo direto a janela de cópia.

## [1.26.4] - 2026-11-10

### Changed
- Editor de PDF: badge preto "Beta" ao lado do título do painel, indicando que a ferramenta
  está em fase Beta.

## [1.26.3] - 2026-10-31

### Changed
- Tema escuro removido: o NuPDF usa sempre o tema claro (também para quem estava no escuro) e
  o botão "Alternar Tema Claro/Escuro" saiu da barra do topo.

## [1.26.2] - 2026-10-31

### Changed
- Tela inicial sem o subtítulo "Leia PDFs, Copie Dados e Assine Digitalmente com Certificado
  ICP-Brasil" abaixo do nome "nupdf.".

## [1.26.1] - 2026-10-31

### Changed
- Nova identidade visual: ícone do selo com o visto (app, atalhos e instalador), nome "nupdf."
  com o ponto vermelho, cores da marca nos temas claro e escuro (botões em #CC343A com texto
  branco no claro e #F2787C com texto preto no escuro) e fonte Inter na interface, no lugar da
  Google Sans (instalador menor).
- Site nupdf.com.br no mesmo padrão das páginas do Zeebs, Kippe, QiPonto e Lacsio, com a nova
  identidade visual.
- GitHub Actions não envia mais e-mail ao gerar a Release.

## [1.26.0] - 2026-10-31

### Changed
- Atualizações agora vêm de arquivos.nukt.com.br (Cloudflare R2) e não mais do GitHub: o
  NuPDF lê o versao.json publicado e confere o tamanho e o SHA-256 do instalador baixado.
- Botão de download do site aponta para o instalador da última versão em arquivos.nukt.com.br.

## [1.25.2] - 2026-10-29

### Changed
- Carimbo da assinatura visível ganha a linha "Assinado com NuPDF - Versão: X.Y.Z", abaixo de
  "Verifique em validar.iti.gov.br".

## [1.25.1] - 2026-10-23

### Changed
- Janela do instalador sem o botão de minimizar: só o de fechar no canto.

## [1.25.0] - 2026-10-22

### Added
- Instalador.exe aberto manualmente instala também a Impressora NuPDF, se ainda não existir
  (com a confirmação de administrador do Windows; recusando, a instalação segue sem ela). A
  atualização automática nunca pede a confirmação.

### Changed
- Ícone do botão "Impressora NuPDF" no topo (documento com engrenagem), para não ser
  confundido com o de imprimir.

### Fixed
- Agente da Impressora NuPDF parava depois de cada atualização até reiniciar o Windows: o
  instalador o religa, e o NuPDF ao abrir o registra para iniciar com o Windows (inclusive
  para outros usuários do mesmo computador).

## [1.24.0] - 2026-10-22

### Added
- Ao assinar, o NuPDF pergunta como salvar: "Atualizar PDF Atual" grava a assinatura no
  próprio arquivo; "Gerar Novo PDF" cria "<nome> - Assinado.pdf" na mesma pasta (sem
  sobrescrever um já existente). Nos dois casos o documento assinado abre em seguida.

### Changed
- O PDF assinado novo passa a se chamar "<nome> - Assinado.pdf" (antes "<nome>_assinado.pdf"),
  no lugar da janela "Salvar como".

## [1.23.2] - 2026-10-22

### Fixed
- Assinatura visível ocupa exatamente a área selecionada no PDF: antes o carimbo ficava menor e
  centralizado dentro dela (margem e redução proporcional padrão do pyHanko), principalmente
  em áreas largas e baixas. O link "validar.iti.gov.br" passa a ficar exatamente sobre o texto.

## [1.23.1] - 2026-10-21

### Changed
- Inclui as mudanças da 1.23.0, cuja Release não chegou a ser publicada: item "Abrir" no
  menu de contexto NuPDF, "Juntar" sem reticências e as correções do Juntar pelo menu.
- Commit de release agora é "Versão - [X.Y.Z]" e a Release do GitHub se chama só "X.Y.Z".

### Fixed
- Compilação do instalador no GitHub Actions: o download do Python embutido tenta de novo
  (até 5 vezes) quando o python.org derruba a conexão.

## [1.23.0] - 2026-10-21

### Added
- Menu de contexto dos PDFs: item "Abrir" no submenu "NuPDF", que abre todos os PDFs
  selecionados numa só janela (uma aba por arquivo).

### Changed
- Item "Juntar..." do menu de contexto renomeado para "Juntar".

### Fixed
- "Juntar" pelo menu de contexto abria cada PDF numa janela separada em vez da tela de
  juntar: o NuPDF.exe transformava a opção --juntar em caminho de arquivo.
- Vários PDFs abertos ao mesmo tempo pelo Explorer (duplo clique/Enter em vários) podiam
  abrir várias janelas do NuPDF: agora o primeiro abre a janela e os outros entregam os
  arquivos a ela.

## [1.22.1] - 2026-10-20

### Changed
- Menu de contexto dos PDFs: submenu "NuPDF" com o item "Juntar..." (como o do PDF24), no lugar
  de "Juntar PDFs com o NuPDF".

## [1.22.0] - 2026-10-19

### Added
- Juntar PDFs: item "Juntar PDFs com o NuPDF" no menu de contexto do Windows (vários PDFs
  selecionados) e botão "Juntar PDFs" no topo do app. A tela lista os arquivos em ordem de
  nome e permite arrastar para reordenar, subir/descer, ordenar, adicionar e remover; o PDF
  juntado ganha um marcador por arquivo de origem e abre no NuPDF.
- Impressora NuPDF (como a do PDF24): imprimir de qualquer programa na impressora "NuPDF"
  gera um PDF em Documentos\NuPDF Impressões, que abre no NuPDF. Instalada/removida pelo
  botão "Impressora NuPDF" no topo do app (pede administrador uma vez); um agente leve recebe
  as impressões e inicia com o Windows.

### Changed
- Versões das dependências fixadas (PySide6 6.11.2, PyMuPDF 1.28.2, pyHanko 0.37.0,
  pyhanko-certvalidator 0.32.1, cryptography 50.0.2): o instalador embute sempre as versões
  testadas.

## [1.21.2] - 2026-10-19

### Changed
- Janela do instalador em três linhas: "Instalando" / "Atualizando", o logo "nupdf" maior e
  "Isso pode levar alguns minutos..." (o mesmo nas telas de concluído e de erro).
- Topo da janela sem o logo (as abas começam à esquerda); tela inicial só com o texto "nupdf",
  sem o ícone.

## [1.21.1] - 2026-10-19

### Changed
- Novo logo "nupdf" em Comfortaa ("nu" na cor do texto e "pdf" no vermelho da marca), no mesmo
  padrão dos logos nukt, nusign, qiponto e flow: no topo da janela (só o texto, sem o ícone),
  na tela inicial e nos títulos da janela do instalador. Fonte Comfortaa (licença OFL)
  incluída no app e embutida no instalador.

## [1.21.0] - 2026-10-08

### Added
- Imprimir: botão "Propriedades" que abre a janela do driver da impressora (cor, frente e
  verso, papel, bandeja, qualidade... conforme a impressora) e atalhos "Cor" (Colorido / Preto
  e Branco) e "Frente e Verso" (um lado, borda longa, borda curta), que só aparecem quando a
  impressora tem o recurso.

### Changed
- A impressão passa a usar a API de impressão do Windows com as configurações do driver
  (antes as opções da impressora não eram aplicadas); preto e branco já envia as páginas em
  tons de cinza; cópias agrupadas pela impressora.

## [1.20.0] - 2026-10-06

### Changed
- Python embutido no NuPDF (C:\NuPDF\python): o pacote oficial do Python 3.14.8 com todas as
  dependências já vem no Instalador.exe - a máquina não precisa de Python instalado, pip nem
  internet para instalar ou atualizar. Instalação/atualização bem mais rápida (sem o pip) e
  Instalador.exe menor (~44 MB). O ambiente fica isolado dos pacotes Python do usuário.
- O instalador não instala mais o Python em C:\Python64 / C:\Python32 (quem já tem as pastas
  continua com elas); na atualização, o ambiente antigo (venv) é removido.

## [1.19.3] - 2026-10-06

### Fixed
- E-mail da release (GitHub Actions): falha "Bad sender address syntax" quando o login SMTP não
  é um endereço de e-mail (ex.: Resend). O remetente passa a vir do secret SMTP_REMETENTE
  (opcional), sem espaços/quebras de linha, e é validado antes do envio.

### Changed
- GitHub Actions: actions/checkout e action-send-mail atualizados para versões em Node 24 (fim
  do aviso de Node.js 20 descontinuado).

## [1.19.2] - 2026-10-06

### Added
- GitHub Actions: ao terminar uma release com sucesso, envia um e-mail "GitHub Actions - Release
  [X.Y.Z] - AAAA-MM-DD - Gerada" com o changelog da versão e um botão para a Release no GitHub
  (destinatário e SMTP configurados em secrets do repositório).

## [1.19.1] - 2026-10-06

### Changed
- Botão "Assinar com Certificado Digital": sem a dica ao passar o mouse; ao clicar, os
  certificados do Windows são carregados em segundo plano com o spinner laranja
  "Carregando Certificados..." no centro da janela, até abrir a tela de assinatura (antes
  a janela ficava parada em máquinas com muitos certificados).

## [1.19.0] - 2026-10-05

### Added
- Editor de PDF: texto alterado ou incluído usa a mesma fonte do documento - a fonte embutida
  no PDF (quando tem todas as letras), a instalada no Windows com o mesmo nome ou, se não
  houver, a fonte é baixada do catálogo de fontes livres (Fontsource / Google Fonts) e
  instalada para o usuário, sem administrador. Sem fonte disponível, usa Helvetica e avisa.
- Inserir Texto: escolha da fonte entre as do documento (já marcando a mais usada na página).

### Changed
- O PDF editado guarda só as letras usadas das fontes incluídas (arquivo menor).

## [1.18.0] - 2026-10-05

### Added
- Editor de Metadados (barra lateral, abaixo de Marcadores): edita Título, Autor, Assunto,
  Palavras-chave, Aplicativo de Origem e Produtor do PDF; ao aplicar, atualiza a data de
  modificação e remove o XMP antigo (para outros leitores não mostrarem os valores antigos).
- Editor de PDF (barra lateral, abaixo do Editor de Metadados): Remover Área (apaga de fato
  texto, imagens e linhas dentro da área), Remover Texto Selecionado, Inserir Texto (tamanho,
  cor e negrito), Substituir Texto Selecionado (mesmo lugar, tamanho e cor) e Localizar /
  Substituir Todos.
- As edições ficam no documento aberto até Salvar, com Ctrl+Z e aviso de alterações não
  salvas; em PDF assinado, o Salvar fica bloqueado e a versão editada é gravada pelo
  "Salvar Como" (-alterado.pdf).

## [1.17.1] - 2026-10-05

### Fixed
- Falha "Failed to parse XMP XML" ao assinar PDFs com metadados XMP malformados (ex.: editados
  por outro programa): o XMP quebrado é trocado por um novo, válido, na própria revisão da
  assinatura - funciona também em PDF já assinado, sem invalidar as assinaturas existentes.

## [1.17.0] - 2026-10-05

### Added
- Botão "Salvar Como" ao lado do Salvar quando um PDF com assinatura digital tem alterações
  (páginas giradas ou texto destacado): grava uma cópia "<nome>-alterado.pdf" com as
  alterações, mesmo que as assinaturas da cópia deixem de valer. O original assinado nunca é
  sobrescrito. Atalho Ctrl+Shift+S.

## [1.16.2] - 2026-10-05

### Changed
- Painel de assinaturas: avisos dos cartões mais curtos e padronizados - "Cadeia de
  Certificação Não Reconhecida.", "Documento Modificado Após Assinatura." e "Alterações
  Permitidas Após Assinatura.".

## [1.16.1] - 2026-10-04

### Changed
- Os instaladores oficiais do Python 3.14.8 (64 e 32 bits) passam a ir embutidos no
  Instalador.exe: a instalação do Python em C:\Python64 / C:\Python32 não depende mais de
  baixar nada na hora. O build baixa os arquivos do python.org e confere o SHA-256.
- A saída de cada etapa da instalação passa a ir para o log do instalador ("Ver Detalhes").

### Fixed
- Falha ao instalar o Python quando a pasta C:\Python64 ou C:\Python32 tinha sido apagada,
  mas o Python continuava registrado no Windows: o instalador agora repara a instalação.

## [1.16.0] - 2026-10-04

### Changed
- O NuPDF passa a usar o Python de C:\Python64 (64 bits). Se a máquina não tiver C:\Python64 e
  C:\Python32, o instalador instala o Python 3.14.8 (64 e 32 bits) nessas pastas - por
  usuário, sem administrador, sem alterar PATH nem associações. O C:\Python32 não é usado
  pelo NuPDF (falha nele é só aviso).
- Na atualização, o ambiente do NuPDF criado com outro Python (o antigo, por usuário) é
  recriado a partir do C:\Python64 - todas as máquinas ficam padronizadas, e em servidores
  RemoteApp o Python deixa de ficar no perfil de um único usuário.

## [1.15.1] - 2026-10-03

### Changed
- Painel de assinaturas: removido o selo "Válida, com ressalvas" dos cartões (a ressalva
  continua na observação, no fim do cartão); assinatura inválida mantém o selo.

## [1.15.0] - 2026-10-03

### Added
- Painel de assinaturas: botão preto "Validar Assinatura", acima de "Atualizar Cadeia
  ICP-Brasil", que abre o validador oficial do ITI (https://validar.iti.gov.br).

### Changed
- Janela do instalador: títulos "Instalando NuPDF" e "Atualizando NuPDF".
- Programas e Recursos do Windows: o NuPDF aparece só como "NuPDF", sem a versão no nome (a
  versão continua na coluna "Versão").

## [1.14.2] - 2026-10-03

### Changed
- Janela do instalador: títulos "Instalando o NuPDF" e "Atualizando o NuPDF" sem reticências e,
  abaixo, a mensagem fixa "Isso pode levar alguns minutos…" no lugar das etapas (a barra de
  progresso continua acompanhando as etapas).

## [1.14.1] - 2026-10-03

### Changed
- Janela "Sobre o NuPDF": removida a linha "Componentes: PySide6 (Qt), PyMuPDF, pyHanko.".

## [1.14.0] - 2026-10-03

### Added
- Instalador com janela própria, clara e limpa (no estilo do Chrome/Gemini): logo, "Instalando
  o NuPDF…" (ou "Atualizando o NuPDF…"), a etapa atual e uma barra de progresso fina,
  centralizada na tela; ao terminar, abre o NuPDF e fecha sozinha. Em caso de erro, mostra a
  mensagem com "Tentar Novamente", "Fechar" e "Ver Detalhes" (log). Fechar a janela no meio
  deixa a instalação terminar em segundo plano.
- A atualização automática passa a usar a mesma janela. O motor continua sendo o Inno Setup,
  embutido no Instalador.exe; /VERYSILENT (Microsoft Store) segue sem janela nenhuma.

## [1.13.3] - 2026-10-02

### Changed
- Tema claro passa a ser o padrão em instalações novas; quem já usava o NuPDF continua no
  tema em que estava.
- Leitor de PDF padrão no Windows 10: "Definir como Padrão" abre a janela do Windows "Como
  você deseja abrir este arquivo?" com o NuPDF e a opção "Sempre usar este aplicativo" -
  sem precisar procurar ".pdf" nas Configurações. Se não resolver, um segundo clique abre
  as Configurações. No Windows 11 o fluxo continua o mesmo.

## [1.13.2] - 2026-10-02

### Changed
- Painel de assinaturas: spinner laranja centralizado no painel enquanto as assinaturas
  digitais são verificadas (também ao atualizar a cadeia ou confiar em um certificado).

## [1.13.1] - 2026-10-02

### Changed
- Painel de assinaturas: o link "Confiar nesta Cadeia" passou a se chamar "Confiar neste
  Certificado" (também no título da confirmação) e não fica mais sublinhado ao passar o mouse.

## [1.13.0] - 2026-10-02

### Added
- Atualização automática silenciosa: ao encontrar uma versão nova (verificação diária), o
  NuPDF baixa o instalador em segundo plano e, no próximo acesso, instala sozinho (só a
  janela de progresso, sem perguntas) e reabre já atualizado - inclusive com o PDF que foi
  aberto naquele acesso. O aviso "Nova Versão Disponível - Atualizar" continua e, com o
  download pronto, instala na hora. Só a cópia instalada em C:\NuPDF se atualiza sozinha.

## [1.12.7] - 2026-10-01

### Changed
- Abertura mais rápida do aplicativo: a fonte do tema é resolvida sem varrer todas as fontes
  instaladas no Windows, e o PyMuPDF e a aba de documento são carregados logo após a janela
  aparecer (PDF aberto pelo Explorer entra depois do primeiro desenho da janela).
- Instalador pré-compila o código do NuPDF: a primeira abertura após instalar/atualizar não
  compila mais tudo na hora.

### Fixed
- Atraso na abertura em máquinas com arquivos recentes em pastas de rede (servidor lento ou
  fora do ar): caminhos de rede da lista de recentes são conferidos em segundo plano.

## [1.12.6] - 2026-10-01

### Changed
- Menu do botão Girar da barra: em documento de uma página só mostra apenas "Girar Página"
  (sem "Girar Todas as Páginas"), como nos menus do botão direito; o menu se ajusta ao
  trocar de aba, excluir ou reordenar páginas.

## [1.12.5] - 2026-10-01

### Changed
- Barras de rolagem mais visíveis em todo o app (documento, miniaturas e painéis): alça com
  cor própria que se destaca do fundo nos temas claro e escuro, mais larga, mais escura ao
  passar o mouse ou arrastar, e com tamanho mínimo maior em documentos com muitas páginas.

## [1.12.4] - 2026-10-01

### Changed
- Documento de uma página só: as opções que não se aplicam somem em vez de aparecer
  desabilitadas - sem os botões Subir, Descer e Excluir na miniatura, sem "Excluir Página" e
  "Girar Todas as Páginas" nos menus do botão direito, e "Girar Página" sem o número.

### Fixed
- Notas das Releases no GitHub com quebras de linha no meio dos itens: o workflow junta as
  linhas de continuação do CHANGELOG antes de publicar.

## [1.12.3] - 2026-09-30

### Fixed
- Botões redondos de ações (Subir, Descer, Girar e Excluir nas miniaturas e a lixeira dos
  Marcadores) com um leve corte no topo da borda: agora são desenhados como círculos
  perfeitos, com antialiasing, mantendo as cores, o realce ao passar o mouse e o estado
  desabilitado.

## [1.12.2] - 2026-09-30

### Changed
- Painel "Páginas": em PDF de uma página só, a miniatura não mostra os botões Subir e Descer
  (nem "Mover Página para Cima/Baixo" no botão direito) - ficam Girar e Excluir.

## [1.12.1] - 2026-09-30

### Changed
- "Atualizar Cadeia ICP-Brasil": o botão mantém a cor vermelha durante o download (antes
  ficava cinza), mostra "Baixando a Cadeia ICP-Brasil" e ignora cliques repetidos até terminar.

## [1.12.0] - 2026-09-30

### Added
- Reordenar páginas no painel "Páginas": botões Subir e Descer sobre a miniatura (com Girar
  e Excluir), "Mover Página para Cima/Baixo" no botão direito e arrastar a miniatura com o
  mouse (uma linha vermelha mostra onde a página vai entrar). Fica em memória até salvar,
  entra na confirmação ao fechar ("páginas reordenadas"), tem desfazer (Ctrl+Z) e é
  bloqueado em documentos assinados.

### Changed
- Painéis laterais com separador abaixo do título (Páginas, Propriedades, Assinaturas e
  Marcadores) e, em Marcadores, também entre os grupos de cor.
- Marcadores sem o total de marcadores; Assinaturas Digitais sem "Verificando assinaturas…",
  sem a contagem e sem "Documento sem Assinatura Digital.".
- "Atualizar Cadeia ICP-Brasil" só aparece quando o PDF tem assinatura digital, no mesmo
  visual do botão "Assinar com Certificado Digital".
- Botões redondos das miniaturas e da lixeira dos marcadores sem cortes nas bordas.

### Fixed
- PDF com estrutura malformada e sem assinatura mostrava "Não foi possível verificar: Parse
  error..." no painel de assinaturas; agora a verificação só roda quando há campo de assinatura.

## [1.11.5] - 2026-09-30

### Fixed
- Assinatura de PDFs com erro de estrutura (tabela de objetos/xref malformada, comum em PDFs
  gerados por sistemas de prefeituras): falhava com "Parse error on indirect object
  reference". O NuPDF agora reconstrói a estrutura do arquivo (sem mudar o conteúdo das
  páginas) e assina. Se o PDF já tiver assinaturas, não é alterado e a mensagem explica o
  motivo (a reconstrução as invalidaria).

## [1.11.4] - 2026-09-30

### Changed
- Painel "Marcadores": separador abaixo do título e sem o texto "Nenhum Marcador." quando o
  documento não tem marcadores (a contagem só aparece quando há algum).

## [1.11.3] - 2026-09-30

### Changed
- Marcadores: botão de remover com fundo vermelho e ícone branco, igual ao de excluir página
  nas miniaturas.

### Fixed
- Painéis laterais (Marcadores, Propriedades e Assinaturas): o estilo do contêiner da lista
  passava para os itens, apagando o fundo dos botões e deixando as dicas pretas; os cartões
  de marcadores voltam a mostrar o fundo previsto no tema.

## [1.11.2] - 2026-09-30

### Fixed
- Painel "Marcadores": passar o mouse sobre um marcador mostrava um card preto (a dica com o
  texto herdava o estilo do item). A dica foi removida - o item já exibe o texto, agora com
  até 160 caracteres - e a dica da lixeira usa o estilo normal do app.

## [1.11.1] - 2026-09-30

### Changed
- Painel "Campos Destacados" renomeado para "Marcadores" ("N Marcadores." / "Nenhum Marcador.").
- Remover marcador pela barra lateral: lixeira ao passar o mouse sobre o item, para os
  marcadores do NuPDF e também os criados em outros editores de PDF ("Outras Cores"); no
  documento, clicar no marcador continua mostrando "Alterar Cor" e "Remover Destaque".
  Tudo com desfazer (Ctrl+Z). A lista mantém a posição de rolagem ao atualizar.

## [1.11.0] - 2026-09-30

### Added
- Painel "Campos Destacados" no menu lateral (abaixo de Assinaturas Digitais): lista todos os
  destaques do documento agrupados por cor/prioridade (Vermelho - Alta, Amarelo - Média,
  Azul - Baixa, Verde - Resolvido e Outras Cores), com o texto destacado e a página. Clicar
  num item leva até ele na página, com um realce momentâneo. A lista acompanha as alterações
  (destacar, remover, mudar a cor e desfazer) e inclui os destaques que já vinham no PDF.

## [1.10.2] - 2026-09-30

### Added
- Pasta ms/ com as imagens da listagem na Microsoft Store: 6 capturas de tela (1920x1080)
  e os logotipos 1:1 (2160x2160), 2:3 (1440x2160) e 16:9 (3840x2160), gerados a partir do
  próprio NuPDF com documentos e certificado fictícios (ms/gerar_imagens.py refaz tudo;
  ms/README.md indica onde cada arquivo vai no Partner Center).

## [1.10.1] - 2026-09-29

### Changed
- Botão "Desfazer" na barra de ações do documento (ao lado de Girar), além do Ctrl+Z;
  fica desabilitado quando não há nada para desfazer.

## [1.10.0] - 2026-09-29

### Added
- Desfazer (Ctrl+Z): volta, passo a passo, destaques (incluir, remover - inclusive os que já
  vinham no PDF - e mudar a cor), giros de página (uma ou todas) e exclusão de página, que
  volta ao lugar com os destaques e giros que tinha. Histórico por aba (até 50 passos),
  mantendo página, zoom e painel; desfazer tudo zera as alterações pendentes. Sem nada a
  desfazer, aparece "Nada para Desfazer".

### Changed
- Instalador sem a pergunta inicial "Isto instalará... Deseja continuar?" (equivale ao
  /SP-). Instalação silenciosa na Microsoft Store: /VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP-.
  A atualização pelo botão do app também passa /SP-.

## [1.9.1] - 2026-09-29

### Changed
- Instalador pronto para instalação/desinstalação silenciosa (ex.: Microsoft Store):
  com /VERYSILENT /SUPPRESSMSGBOXES /NORESTART instala em segundo plano sem abrir o NuPDF
  no fim (o /SILENT da atualização pelo botão do app continua reabrindo o programa), e a
  desinstalação com /VERYSILENT remove tudo sem perguntas. O instalador passa a gravar um
  log em %TEMP% (Setup Log) para diagnóstico.

## [1.9.0] - 2026-09-29

### Added
- Cadeia oficial ICP-Brasil: o instalador baixa o pacote do ITI (raízes v5, v6, v10, v11 e
  v12 e todas as ACs credenciadas) para C:\NuPDF\cadeias\icp-brasil, e o painel de
  assinaturas ganhou "Atualizar Cadeia ICP-Brasil" para baixar de novo quando surgirem ACs
  novas. Sem internet na instalação, ela continua normalmente.
- AC intermediária que ainda faltar é buscada automaticamente pelo endereço indicado no
  próprio certificado (só para as assinaturas não reconhecidas).
- "Confiar nesta Cadeia" no cartão de uma assinatura não reconhecida (como o "Adicionar a
  certificados confiáveis" do Adobe), com confirmação.

### Changed
- Assinatura seguida de alterações permitidas pelo documento (outra assinatura, carimbo)
  continua válida, com a observação "Houve alterações permitidas depois desta assinatura",
  como no Adobe; só alterações não permitidas geram ressalva.
- Só as raízes do pacote ICP-Brasil são âncoras de confiança (as ACs servem apenas para
  montar o caminho).

## [1.8.0] - 2026-09-29

### Added
- Excluir página: pelo botão direito na página ("Excluir Página N") ou pela miniatura
  (botão vermelho de lixeira ao passar o mouse, ou botão direito), sempre com confirmação
  ("Excluir" / "Cancelar"). A exclusão fica só em memória até o "Salvar" (o arquivo não
  muda antes disso) e mantém giros e destaques já feitos. Bloqueada em documentos assinados
  e na última página.
- Girar página pela miniatura: botão cinza de girar ao passar o mouse (centralizado ao lado
  do de excluir) ou botão direito ("Girar Página N"). As miniaturas passam a mostrar a
  página girada como na tela.
- Confirmação ao fechar também quando há páginas giradas ou excluídas não salvas: a janela
  "Alterações Não Salvas" lista o que mudou (ex.: "páginas giradas e texto destacado").

### Changed
- Janela de alterações não salvas: "Não Salvar" em cinza escuro e "Cancelar" virou
  "Fechar" (vermelho), que fecha só a janela e mantém a aba aberta.

### Fixed
- Miniatura de página girada aparecia duplicada (desenho antigo sobreposto ao novo).

## [1.7.1] - 2026-09-28

### Changed
- Menu do botão direito: removidos "Selecionar tudo" (o Ctrl+A continua) e "Copiar texto
  da página N"; "Destacar" só aparece quando há texto selecionado; "Copiar" mostra o
  aviso "Texto Copiado", como o botão flutuante; "Girar página N" passou a "Girar Página N".

## [1.7.0] - 2026-09-28

### Added
- Cores do destaque por prioridade: Azul - Prioridade Baixa, Amarelo - Prioridade Média,
  Vermelho - Prioridade Alta e Verde - Resolvido. O "Destacar" usa a última cor escolhida
  (lembrada entre as sessões) e a seta ao lado abre as quatro cores; no botão direito,
  "Destacar" virou um submenu com as cores. A prioridade também fica gravada no PDF e
  aparece ao passar o mouse sobre o destaque em outros leitores (Adobe etc.).
- Clicar sobre um texto destacado mostra "Alterar Cor" e "Remover Destaque" (também no
  botão direito: "Alterar Cor do Destaque" e "Remover Destaque"). Vale para os destaques
  feitos no NuPDF e para os que já vinham no PDF; o "Salvar" grava a mudança.
- Confirmação ao fechar uma aba (ou o NuPDF) com destaques não salvos: "Salvar", "Não
  Salvar" ou "Cancelar". Em documentos assinados, onde os destaques não podem ser salvos,
  a escolha é "Fechar sem Salvar" ou "Cancelar".

## [1.6.0] - 2026-09-28

### Added
- Botão "Destacar" ao lado do "Copiar" quando há texto selecionado (e também no menu do
  botão direito, abaixo de "Copiar"): pinta o texto selecionado de amarelo, uma faixa por
  linha, inclusive em seleções de várias páginas, e mostra "Texto Destacado". O "Salvar"
  grava os destaques no PDF (anotações de marca-texto padrão, visíveis em qualquer leitor)
  e a impressão os inclui. Em documentos assinados dá para destacar, mas o "Salvar" fica
  desabilitado (salvar invalidaria as assinaturas).

### Changed
- Script do instalador renomeado para `criar_atalho_appid.ps1`.

## [1.5.0] - 2026-09-26

### Added
- Verificação automática de nova versão no máximo 1x por dia (conferida de hora em hora,
  inclusive com o NuPDF aberto por vários dias). Quando há versão nova, aparece no topo o
  aviso "Nova Versão X.Y.Z Disponível - Atualizar", no mesmo visual do aviso de leitor
  padrão; um clique já baixa e instala a atualização. O aviso continua visível ao reabrir o
  NuPDF e some quando a versão é instalada.

## [1.4.1] - 2026-09-26

### Fixed
- Instalação/atualização: o NuPDF só é aberto depois de o instalador concluir todas as
  etapas (ambiente, dependências, NuPDF.exe e atalhos); antes ele abria logo após a cópia
  dos arquivos, no meio da atualização.

## [1.4.0] - 2026-09-26

### Added
- Aviso "O NuPDF não é o Leitor de PDF Padrão" no topo da janela (ao lado de Verificar
  Atualizações) quando os PDFs abrem em outro programa. Ao clicar, a janela "Tornar o NuPDF
  o Leitor de PDF Padrão" mostra o leitor atual e o botão "Definir como Padrão", que abre a
  página do NuPDF em Configurações > Aplicativos > Aplicativos padrão do Windows (onde se
  clica em "Definir padrão" - o Windows não permite que um programa se torne padrão
  sozinho). O aviso some assim que o NuPDF passa a ser o padrão.
- Instalador registra o NuPDF em "Aplicativos padrão" das Configurações do Windows
  (removido na desinstalação).

## [1.3.0] - 2026-09-26

### Added
- Impressão própria, que não trava o NuPDF com impressoras de rede fora do ar: janela
  "Imprimir Documento" com impressora (a padrão indicada com "( Padrão )"), Todas / Página
  Atual / Intervalo (ex.: 1-3, 5) e número de cópias; o envio acontece em segundo plano,
  com progresso e opção de cancelar.
- Girar com duas opções (seta ao lado do botão Girar): "Girar Página Atual" (Ctrl+Shift+R)
  e "Girar Todas as Páginas" (Ctrl+R), também no menu de contexto. O "Salvar" grava a
  rotação no PDF; em documentos assinados a rotação é só de visualização e o "Salvar" fica
  desabilitado (salvar invalidaria as assinaturas).
- Assinatura visível com a logo ICP-Brasil entre a barra lateral e o texto, e o endereço
  "validar.iti.gov.br" clicável (link para https://validar.iti.gov.br - adicionado só na
  primeira assinatura do documento, para não afetar a validade das anteriores).
- Clicar numa assinatura visível na página abre o painel "Assinaturas Digitais" e destaca
  a assinatura correspondente, como no Adobe Reader.

### Changed
- Carimbo da assinatura: "Assinado Digitalmente por :", "Data/Hora:" e CPF exibido completo.
- Painel "Assinaturas Digitais": "N Assinatura(s) Encontrada(s)", sem o selo "Assinatura
  válida" (ressalvas e erros continuam destacados) e sem Motivo/Local.
- Diálogo "Assinar Documento": certificado escolhido só por clique na lista, com
  "Válido Até" no rótulo e separador " - "; status só aparece quando há problema;
  aparência "Visível ( Posicionar na Página )"; botão Cancelar em cinza escuro.
- Aviso ao posicionar a assinatura: "Clique ou Arraste na Página para Posicionar a
  Assinatura • ESC - Cancela".
- Confirmação de link externo: "Abrir Link Externo", "O Documento está Tentando Acessar :",
  "Deseja Continuar ?", botões "Sim" (laranja) e "Não" (cinza), sem ícone.
- Botões Cancelar/Fechar dos diálogos padronizados em cinza escuro; seleção em cinza nas
  listas e caixas de seleção; botões de opção e caixas de marcação no visual do app.
- Dicas dos botões com iniciais maiúsculas (ex.: "Página Anterior", "Aumentar Zoom") e
  seta do menu de zoom no mesmo padrão do Girar.
- "Limpar Tudo" dos arquivos recentes com a dica "Limpar a Lista de Arquivos Recentes
  ( os Arquivos não são Apagados )"; aviso "Texto Copiado".
- Instalação e atualização: ao terminar, o instalador fecha sozinho (sem a página final) e
  abre o NuPDF automaticamente.
- Removidos os botões "Mover página" e "Selecionar texto" da barra de ferramentas.

## [1.2.2] - 2026-09-26

### Changed
- Janela "Verificar Atualizações": sem o botão "Cancelar" durante o download (fechar a
  janela pelo X ou Esc continua cancelando).

## [1.2.1] - 2026-09-26

### Changed
- Programas e Recursos / Aplicativos instalados: nome exibido com a versão
  ("NuPDF 1.2.1"), no mesmo padrão dos demais programas, atualizado a cada instalação.

## [1.2.0] - 2026-09-26

### Added
- Desinstalador: o NuPDF aparece em "Aplicativos instalados" / "Programas e Recursos" do
  Windows, com nome, ícone, versão e editora. A desinstalação fecha o NuPDF aberto,
  remove os atalhos, o registro em "Abrir com" para .pdf e a pasta C:\NuPDF (inclusive o
  ambiente Python); as preferências do usuário em %APPDATA%\NuPDF são mantidas.

## [1.1.1] - 2026-09-26

### Changed
- Site de apresentação: card "Copie com um clique" descreve o botão "Copiar" que aparece ao
  selecionar texto no PDF.

## [1.1.0] - 2026-09-26

### Added
- Botão "Copiar" que aparece junto do texto ao selecioná-lo no PDF (arrastar, duplo ou
  triplo clique, seleção retangular): um clique copia o texto e mostra "Texto copiado".
  Some ao clicar fora, iniciar outra seleção ou pressionar Esc; não aparece no Ctrl+A.
- Site de apresentação: alternância de tema claro/escuro no topo, com o claro como padrão
  (a escolha fica salva no navegador).

### Changed
- Site de apresentação: todo o conteúdo visível em uma tela de computador, sem rolagem
  (1366×768 e 1280×720).

## [1.0.1] - 2026-09-26

### Changed
- Janela "Sobre": descrição "Leia PDFs, Copie Dados e Assine Digitalmente com Certificado
  ICP-Brasil." em uma única linha (janela mais larga).
- Painel "Assinaturas Digitais": texto "Documento sem Assinatura Digital." e sem o botão
  "Assinar documento" no rodapé (a ação fica no botão "Assinar com Certificado Digital" da
  barra de ferramentas).

## [1.0.0] - 2026-09-26

### Added
- Assinatura com os certificados digitais instalados no Windows (repositório Pessoal): o
  formulário mostra uma lista com busca por nome ou CPF/CNPJ (vencidos ocultos) e lembra o
  último certificado usado. A chave privada não sai do Windows, que pede a senha/PIN quando
  o certificado é protegido; a cadeia de certificação é embutida na assinatura.
- Painel "Propriedades do Documento": metadados do PDF (nome, tamanho, páginas, tamanho da
  página, versão, título, autor, assunto, palavras-chave, aplicativo de criação, gerador,
  datas de criação e modificação e proteção).

### Changed
- Menu lateral (Páginas, Propriedades e Assinaturas) só aparece com documento aberto.
- Nome do documento sem a extensão ".pdf" no título da janela, na aba, nos recentes, no
  pedido de senha e na fila de impressão; título da janela no formato
  "NuPDF - Versão: X.Y.Z - nome do documento".
- Painel de páginas: título "Páginas" sem caixa-alta e centralizado sobre as miniaturas,
  painel mais estreito e sem barra de rolagem horizontal.
- Títulos e dicas "Propriedades do Documento" e "Assinaturas Digitais" no mesmo padrão.
- "Limpar tudo" passa a "Limpar Tudo"; botão OK da janela "Sobre" na cor de destaque.
- Site de apresentação com os textos atualizados (cópia de texto e assinatura com
  certificado do Windows).

### Removed
- Assinatura por arquivo de certificado (.pfx/.p12) com senha, substituída pela lista de
  certificados do Windows.
- Assinatura com token/cartão A3 via PKCS#11 (biblioteca `python-pkcs11`).
- Detecção automática de dados para copiar (CPF, CNPJ, datas, valores e campos
  "Rótulo: valor"), substituída pelo painel de propriedades.

### Fixed
- Janela "Verificar Atualizações" recentralizada sobre o NuPDF ao crescer.
- Botão de fechar da aba afastado da borda direita.

## [0.3.2] - 2026-09-26

### Changed
- Janela "Verificar Atualizações": um único botão centralizado ("Atualizar", trocado por
  "Cancelar" durante o download), sem o "Fechar" no rodapé.
- Novidades da atualização com espaçamento após os títulos (Novidades, Alterações,
  Correções) e entre os itens.

### Fixed
- A área de novidades da janela de atualização cresce conforme o conteúdo, sem ocultar
  itens (barra de rolagem só em notas muito longas).
- Endereços e trechos de código nas novidades apareciam vazios.

## [0.3.1] - 2026-09-26

### Changed
- Barra de ferramentas (salvar, imprimir, seleção, mão, ajustes de zoom, girar, buscar e
  "Assinar com Certificado Digital") só aparece com documento aberto; sem documento a
  tela inicial ocupa a janela inteira.
- Botão "Abrir" removido da barra de ferramentas: a abertura é feita pelo botão central
  "Abrir PDF", pelo "+" das abas, por Ctrl+O ou arrastando o arquivo.
- Botão "+" das abas só aparece quando há um ou mais documentos abertos.
- Arquivos recentes mostram só o nome do arquivo (nomes longos são abreviados); ao passar
  o mouse aparece, ao lado da lixeira, um botão de pasta que abre o Explorer com o arquivo
  selecionado (também no menu do botão direito).
- Janela "Verificar Atualizações": sem o botão "Fechar" no rodapé quando ele seria o único
  botão (a janela fecha pelo X ou Esc).
- Site de apresentação: tag do Google Analytics adicionada.

## [0.3.0] - 2026-09-26

### Added
- Botão "Verificar atualizações" na barra do topo (à esquerda do botão de tema): consulta
  a última release no GitHub e, se houver versão mais nova, mostra a versão, o tamanho e
  as novidades. "Atualizar" baixa o `Instalador.exe` para `C:\NuPDF` com barra de
  progresso (cancelável), confere o arquivo, executa a instalação em modo silencioso e
  fecha o NuPDF, que é reaberto automaticamente ao final.
- Verificação discreta ao abrir o NuPDF: se existir versão nova, o ícone do botão fica
  destacado, sem abrir janela.

### Changed
- Site de apresentação: removida a seção com a captura de tela do aplicativo.

## [0.2.1] - 2026-09-26

### Changed
- Site de apresentação publicado em https://nupdf.com.br (Cloudflare Workers com
  arquivos estáticos, configurado pelo `wrangler.jsonc` da raiz), com o título "NuPDF -
  Leitor de PDF Leve com Assinatura Digital ICP-Brasil" e sem barra de rolagem visível.

### Fixed
- Tela inicial: espaçamento entre "ou" e "Arraste um Arquivo para esta Janela" igual ao
  espaçamento entre o botão "Abrir PDF" e o "ou".

## [0.2.0] - 2026-09-25

### Added
- Arquivos recentes da tela inicial podem ser removidos individualmente (ícone de lixeira
  ao passar o mouse ou botão direito → "Remover da lista") ou todos de uma vez
  ("Limpar tudo"). Só a lista é limpa; os arquivos não são apagados.
- Página de apresentação do NuPDF em Astro (pasta `site/`), estática e compatível com o
  Cloudflare Pages, com botão de download do `Instalador.exe` da última release e link
  para o repositório no GitHub.

### Changed
- A janela abre maximizada por padrão.
- Novo ícone do aplicativo, sem a letra "N": folha com traço de assinatura, em várias
  resoluções (16 a 256 px) no `nupdf.ico`.
- Fonte da interface trocada para Google Sans, embutida em `assets/fonts` (com Segoe UI
  como alternativa).
- Botão "Assinar" renomeado para "Assinar com Certificado Digital".
- Textos da tela inicial: subtítulo "Leia PDFs, Copie Dados e Assine Digitalmente com
  Certificado ICP-Brasil" e instrução de arrastar em duas linhas ("ou" / "Arraste um
  Arquivo para esta Janela").

### Fixed
- Botão de fechar da aba e botão "+" alinhados verticalmente com o nome do documento.
- Itens removidos da lista de recentes e do painel de assinaturas não ficam mais
  desenhados por cima do cartão até serem descartados.
- Dados pessoais reais nos testes (`verificar.py`) e em um comentário de `nupdf/dados.py`
  substituídos por dados fictícios.

## [0.1.0] - 2026-09-25

### Added
- Leitor de PDF com abas, renderização sob demanda (PyMuPDF), zoom (Ctrl+roda, 25%–500%),
  ajuste à largura/página, rotação da visualização, modo mão e navegação por página.
- Seleção de texto em ordem visual (arrastar, duplo clique = palavra, triplo = linha,
  Alt+arrastar = seleção retangular), Ctrl+C/Ctrl+A e menu de contexto.
- Busca no documento (Ctrl+F) com destaque de todas as ocorrências.
- Painel "Dados do documento": detecta pares "Rótulo: valor", CPF, CNPJ (inclusive
  alfanumérico), datas, valores, e-mails, telefones, CEP, chave de acesso NF-e e linha
  digitável — um clique copia.
- Assinatura digital PAdES (SHA-256) com certificado ICP-Brasil A1 (.pfx) ou A3
  (token/cartão via PKCS#11), visível (posicionada na página) ou invisível, com carimbo
  de tempo opcional. Atualização incremental preserva assinaturas anteriores.
- Painel de assinaturas com validação de integridade, cobertura e cadeia de confiança.
- Miniaturas, arquivos recentes, arrastar e soltar, impressão, tema claro/escuro.
- Instância única: PDFs abertos pelo Explorer com o NuPDF já aberto viram abas novas.
- Instalador (Inno Setup + instalar.ps1, mesmo modelo do Zeebs): instala em C:\NuPDF
  sem pedir administrador, cria atalhos na Área de Trabalho e no Menu Iniciar, compila o
  launcher NuPDF.exe e registra o NuPDF em "Abrir com" para arquivos .pdf.
