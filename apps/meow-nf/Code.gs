// Meow NF: sobe notas fiscais no Arquivo Digital, no padrão
// "FORNECEDOR NF número $valor vDD.MM.pdf", na pasta Ano / Mês / Dia do vencimento.

const ROOT_ID = '1OeCSSDezpvkQgpTROcJzfa4waNLvDaLZ'; // "- (Meow) Arquivo Digital"
const MESES = ['Janeiro','Fevereiro','Março','Abril','Maio','Junho','Julho',
  'Agosto','Setembro','Outubro','Novembro','Dezembro'];
// Código opcional para a equipe (deixe '' para não pedir). Mude e reimplante para trocar.
const CODIGO = 'miau';

function doGet() {
  return HtmlService.createHtmlOutputFromFile('Index')
    .setTitle('Meow NF')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1');
}

function precisaCodigo() { return CODIGO !== ''; }

function confere_(codigo) {
  if (CODIGO && String(codigo || '').trim().toLowerCase() !== CODIGO) {
    throw new Error('Código incorreto.');
  }
}

// Lê o PDF e devolve os campos para conferir (ver Leitor.gs).
function lerNota(pdfBase64, codigo) {
  confere_(codigo);
  return ler(pdfBase64);
}

// Acha subpasta cujo nome bate com o teste; cria com `novoNome` se não existir.
function pasta_(pai, teste, novoNome) {
  const it = pai.getFolders();
  while (it.hasNext()) {
    const f = it.next();
    if (teste(f.getName().trim())) return f;
  }
  return pai.createFolder(novoNome);
}

function pastaDestino_(ano, mes, dia) {
  const root = DriveApp.getFolderById(ROOT_ID);
  const fAno = pasta_(root, n => n === String(ano), String(ano));
  const mm = String(mes).padStart(2, '0');
  // aceita "12. Dezembro", "01 - Janeiro", "1. Janeiro"...
  const fMes = pasta_(fAno, n => {
    const m = n.match(/^(\d{1,2})\s*[.\-–]/);
    return m && Number(m[1]) === Number(mes);
  }, mm + ' - ' + MESES[mes - 1]);
  const dd = String(dia).padStart(2, '0');
  const fDia = pasta_(fMes, n => /^\d{1,2}$/.test(n) && Number(n) === Number(dia), dd);
  return fDia;
}

function montaNome(d) {
  const forn = String(d.fornecedor || '').trim().toUpperCase().replace(/\s+/g, ' ');
  const nf = String(d.nf || '').replace(/\D/g, '').replace(/^0+(?=\d)/, '');
  const valor = Number(d.valor).toFixed(2).replace('.', ',');
  const [, mm, dd] = String(d.vencimento).split('-');
  if (!forn || !nf || !(Number(d.valor) > 0) || !dd) throw new Error('Dados incompletos.');
  return forn + ' NF ' + nf + ' $' + valor + ' v' + dd + '.' + mm + '.pdf';
}

// d: {fornecedor, nf, valor (número), vencimento "AAAA-MM-DD", pdfBase64, codigo, forcar, cnpjRaiz}
function enviar(d) {
  confere_(d.codigo);
  const nome = montaNome(d);
  const [ano, mes, dia] = String(d.vencimento).split('-').map(Number);
  const pasta = pastaDestino_(ano, mes, dia);

  if (!d.forcar && pasta.getFilesByName(nome).hasNext()) {
    return { duplicado: true, nome: nome, caminho: caminho_(pasta) };
  }
  const bytes = Utilities.base64Decode(d.pdfBase64);
  if (bytes.length > 40 * 1024 * 1024) throw new Error('Arquivo grande demais (máx. 40 MB).');
  const blob = Utilities.newBlob(bytes, 'application/pdf', nome);
  const file = pasta.createFile(blob);
  if (d.cnpjRaiz) lembraApelido_(d.cnpjRaiz, String(d.fornecedor).trim().toUpperCase());
  return { ok: true, nome: nome, caminho: caminho_(pasta), url: file.getUrl() };
}

function caminho_(pasta) {
  const partes = [];
  let f = pasta;
  for (let i = 0; i < 3 && f; i++) {
    partes.unshift(f.getName());
    const p = f.getParents();
    f = p.hasNext() ? p.next() : null;
  }
  return partes.join(' / ');
}
