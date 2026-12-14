# Meow NF: app para subir notas fiscais

App web (Google Apps Script) para a equipe subir notas pelo celular.

O que ele faz:
- Pede fornecedor, número da NF, valor, vencimento e a foto ou PDF da nota.
- Junta várias fotos num PDF só.
- Salva o arquivo como `FORNECEDOR NF número $valor vDD.MM.pdf` em `- (Meow) Arquivo Digital / Ano / Mês / Dia do vencimento`.
- Cria a pasta do dia ou do mês se ela ainda não existir. Meses novos ficam no formato `01 - Janeiro`.
- Avisa se já existe uma nota com o mesmo nome na pasta.
- Roda com a conta de quem publica, então a equipe não precisa ter acesso ao Drive.

## Publicar (uma vez, uns 5 minutos)

1. Entre em script.google.com com a conta dona do Arquivo Digital (caiocosta.coffeeshop). Clique em **Novo projeto** e renomeie para "Meow NF".
2. Cole o conteúdo de `Code.gs` no arquivo `Código.gs`.
3. Crie o arquivo HTML: **+ › HTML**, com o nome `Index`, e cole o conteúdo de `Index.html`.
4. Em **Configurações do projeto**, marque "Mostrar arquivo de manifesto appsscript.json". Depois cole o conteúdo de `appsscript.json`.
5. Troque o código da equipe na linha `const CODIGO = 'miau'` de `Code.gs`. Para não pedir código nenhum, use `''`.
6. Clique em **Implantar › Nova implantação › App da Web**, com "Executar como: **Eu**" e "Quem pode acessar: **Qualquer pessoa**". Autorize o acesso ao Drive.
7. Copie o link `/exec` e mande para a equipe. No celular, dá para usar "Adicionar à tela inicial".

Para atualizar depois de mudar o código, use **Implantar › Gerenciar implantações › editar › Nova versão**. O link continua o mesmo.
