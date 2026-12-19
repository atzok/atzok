# Meow NF: app para subir notas fiscais

App web (Google Apps Script) para subir notas fiscais em PDF.

O que ele faz:
- Você sobe o PDF da nota (DANFE e boleto).
- O app lê a nota com o OCR do Google Drive (`Leitor.gs`) e preenche fornecedor, número, valor e vencimento.
- Você confere, corrige o que precisar e confirma.
- Ele acha o número e o CNPJ pela chave de acesso, validando o dígito verificador.
- O valor é o que mais se repete entre nota e boleto. O vencimento é a data que vem logo depois de "vencimento".
- O fornecedor sai do apelido guardado pelo CNPJ. Os de partida são BEBS, HNK, AMBEV, FG7, R2M e MAXCLEAN. Quando você corrige o nome de um fornecedor novo, o app aprende para as próximas notas.
- Salva o arquivo como `FORNECEDOR NF número $valor vDD.MM.pdf` em `- (Meow) Arquivo Digital / Ano / Mês / Dia do vencimento`.
- Cria a pasta do dia ou do mês se ela ainda não existir. Meses novos ficam no formato `01 - Janeiro`.
- Avisa se já existe uma nota com o mesmo nome na pasta.
- Roda com a conta de quem publica, então a equipe não precisa ter acesso ao Drive.

## Publicar (uma vez, uns 5 minutos)

1. Entre em script.google.com com a conta dona do Arquivo Digital (caiocosta.coffeeshop). Clique em **Novo projeto** e renomeie para "Meow NF".
2. Cole o conteúdo de `Code.gs` no arquivo `Código.gs`. Depois crie o arquivo `Leitor.gs` em **+ › Script** e cole o conteúdo de `Leitor.gs`.
3. Crie o arquivo HTML: **+ › HTML**, com o nome `Index`, e cole o conteúdo de `Index.html`.
3b. Em **Serviços (+)**, adicione **Drive API**, versão v3. É ela que faz o OCR.
4. Em **Configurações do projeto**, marque "Mostrar arquivo de manifesto appsscript.json". Depois cole o conteúdo de `appsscript.json`.
5. Troque o código da equipe na linha `const CODIGO = 'miau'` de `Code.gs`. Para não pedir código nenhum, use `''`.
6. Clique em **Implantar › Nova implantação › App da Web**, com "Executar como: **Eu**" e "Quem pode acessar: **Qualquer pessoa**". Autorize o acesso ao Drive.
7. Copie o link `/exec` e mande para a equipe. No celular, dá para usar "Adicionar à tela inicial".

Para atualizar depois de mudar o código, use **Implantar › Gerenciar implantações › editar › Nova versão**. O link continua o mesmo.

## Versão no Claude (funcionando)

`claude-app.html` está publicado como app no claude.ai: https://claude.ai/artifact/RpE9kTQcBbkhgEVCc9K8GB

- A leitura é feita pelo Claude. O app converte as páginas do PDF em imagem e pede de volta razão social, CNPJ, número, valor e vencimento.
- Para salvar, usa o conector Google Drive de quem abre o app. Busca a pasta Ano / Mês / Dia, cria a que faltar, avisa se a nota já existe e sobe o PDF.
- Os apelidos aprendidos ficam guardados no navegador de quem usa o app.
- A versão Apps Script acima continua como alternativa para quem não usa o claude.ai.

## Várias notas (v4)
No app do Claude dá para escolher vários PDFs de uma vez. Cada nota vira um cartão, lido uma por vez; confere e salva uma a uma ou em "SALVAR TODAS".
