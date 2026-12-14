// Leitura automática da nota: OCR do Google Drive + regras para DANFE e boleto.

// Raiz do CNPJ (8 dígitos) -> apelido usado nos nomes dos arquivos.
// O app aprende sozinho: quando você corrige o fornecedor e salva, ele guarda.
const APELIDOS_PADRAO = {
  '43760650': 'BEBS', '02864417': 'HNK', '07526557': 'AMBEV', '18694748': 'FG7',
  '09529437': 'R2M', '48618624': 'MAXCLEAN'
};
const CNPJ_MEOW = ['44444093', '69604358'];

function apelidos_() {
  const salvo = PropertiesService.getScriptProperties().getProperty('apelidos');
  return Object.assign({}, APELIDOS_PADRAO, salvo ? JSON.parse(salvo) : {});
}
function lembraApelido_(raiz, apelido) {
  if (!raiz || !apelido) return;
  const p = PropertiesService.getScriptProperties();
  const m = JSON.parse(p.getProperty('apelidos') || '{}');
  m[raiz] = apelido; p.setProperty('apelidos', JSON.stringify(m));
}

// Converte o PDF num Google Doc temporário com OCR e devolve o texto.
function ocr_(bytes) {
  const blob = Utilities.newBlob(bytes, 'application/pdf', 'meow-nf-ocr.pdf');
  const doc = Drive.Files.create(
    { name: 'meow-nf-ocr-temp', mimeType: 'application/vnd.google-apps.document' },
    blob, { ocrLanguage: 'pt' });
  try { return DocumentApp.openById(doc.id).getBody().getText(); }
  finally { Drive.Files.remove(doc.id); }
}

function ler(pdfBase64) {
  const texto = ocr_(Utilities.base64Decode(pdfBase64));
  const r = extrai(texto, apelidos_());
  return r;
}

// ---- regras puras (testáveis fora do Apps Script) ----

function dvChave_(c) {
  let soma = 0, peso = 2;
  for (let i = 42; i >= 0; i--) { soma += Number(c[i]) * peso; peso = peso === 9 ? 2 : peso + 1; }
  const dv = 11 - (soma % 11);
  return dv >= 10 ? 0 : dv;
}

// Acha a chave de acesso (44 dígitos, com dígito verificador válido).
function chave_(texto) {
  const corridas = texto.replace(/(\d)[ \t]+(?=\d)/g, '$1').match(/\d{44,}/g) || [];
  for (const run of corridas) {
    for (let i = 0; i + 44 <= run.length; i++) {
      const c = run.substr(i, 44);
      const uf = Number(c.substr(0, 2)), mod = c.substr(20, 2);
      if (uf >= 11 && uf <= 53 && (mod === '55' || mod === '65') && dvChave_(c) === Number(c[43])) {
        return { cnpj: c.substr(6, 14), nf: String(Number(c.substr(25, 9))) };
      }
    }
  }
  return null;
}

function num_(s) { // "7.704,78" / "2.610.00" / "781,52"
  const m = s.match(/^(.*)[.,](\d{2})$/);
  return m ? Number(m[1].replace(/[.,]/g, '') + '.' + m[2]) : NaN;
}

function data_(d, m, a) {
  const dd = Number(d), mm = Number(m), aa = Number(a);
  if (dd < 1 || dd > 31 || mm < 1 || mm > 12 || aa < 2020 || aa > 2100) return null;
  return aa + '-' + String(mm).padStart(2, '0') + '-' + String(dd).padStart(2, '0');
}

function extrai(texto, mapa) {
  const out = { fornecedor: '', nf: '', valor: null, vencimento: '', cnpjRaiz: '', razao: '' };
  const t = texto.replace(/\r/g, '');

  // 1. Chave de acesso: CNPJ do emitente e número da NF.
  const ch = chave_(t);
  if (ch) { out.cnpjRaiz = ch.cnpj.substr(0, 8); out.nf = ch.nf; }

  // 2. CNPJ: o primeiro que não é do Meow.
  if (!out.cnpjRaiz) {
    const cnpjs = t.match(/\d{2}\.\d{3}\.\d{3}[\/.]\d{4}-\d{2}/g) || [];
    const c = cnpjs.map(x => x.replace(/\D/g, '').substr(0, 8)).find(x => CNPJ_MEOW.indexOf(x) < 0);
    if (c) out.cnpjRaiz = c;
  }

  // 3. Número da NF: "Nº 000.033.552", "N. 000361040", "NF-e 000.002.262".
  if (!out.nf) {
    const m = t.match(/\bN(?:F-?e|[º°o]|\.)?\s*[:.]?\s*(\d{3}[ .]?\d{3}[ .]?\d{3})\b/i)
      || t.match(/\bN[º°]?\s*[:.]?\s*(\d{4,9})\b/);
    if (m) out.nf = String(Number(m[1].replace(/\D/g, '')));
  }

  // 4. Valor: o valor que mais se repete (nota + boleto), com bônus perto de "total da nota"/"valor do documento".
  const re = /\b\d{1,3}(?:[.,]\d{3})*[.,]\d{2}\b/g;
  const conta = {};
  let m;
  while ((m = re.exec(t))) {
    const v = num_(m[0]);
    if (!(v >= 1)) continue;
    const antes = t.substr(Math.max(0, m.index - 80), 80).toUpperCase();
    const bonus = /TOTAL DA NOTA|VALOR DO DOCUMENTO|VALOR A PAGAR|VALOR DA FATURA/.test(antes) ? 2 : 0;
    conta[v] = (conta[v] || 0) + 1 + bonus;
  }
  const vals = Object.keys(conta).map(Number).sort((a, b) => conta[b] - conta[a] || b - a);
  if (vals.length) out.valor = vals[0];

  // 5. Vencimento: primeira data logo depois de "venc"/"vcto"; senão, a maior data.
  const reD = /\b(\d{2})[\/.](\d{2})[\/.](\d{4})\b/g;
  const datas = [];
  while ((m = reD.exec(t))) {
    const d = data_(m[1], m[2], m[3]);
    if (d) datas.push({ d, i: m.index });
  }
  const reV = /VENC|VCTO|VICTO|VENDIMENTO/gi;
  let achou = '';
  while (!achou && (m = reV.exec(t))) {
    const x = datas.find(o => o.i > m.index && o.i - m.index < 90);
    if (x) achou = x.d;
  }
  if (!achou && datas.length) achou = datas.map(o => o.d).sort().pop();
  out.vencimento = achou;

  // 6. Fornecedor: apelido conhecido pelo CNPJ; senão, a primeira palavra da razão social.
  const rz = t.match(/RECE\w*\s+DE\s+(.+?)\s+OS\s+PRODUTOS/i)
    || t.match(/^(?!.*MEOW)(.*\b(?:LTDA|S\.?\/?A|EIRELI|ME)\b.*)$/im);
  if (rz) out.razao = rz[1].trim();
  if (out.cnpjRaiz && mapa[out.cnpjRaiz]) out.fornecedor = mapa[out.cnpjRaiz];
  else if (out.razao) out.fornecedor = out.razao.split(/\s+/)[0].toUpperCase().replace(/[^A-Z0-9]/g, '');
  return out;
}
