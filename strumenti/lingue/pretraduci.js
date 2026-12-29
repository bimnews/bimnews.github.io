// Scrive nell'HTML di /<lingua>/index.html le traduzioni di assets/lingue/<lingua>.json, così le pagine si leggono
// nella loro lingua anche senza JavaScript. Usa le stesse regole del motore di index.html (EX, BL, RISKY, MESI e
// pattern() si leggono da lì, per non avere due copie). Al caricamento il motore traduce solo le parti create dal JS.
// Lo richiama strumenti/lingue/pagine.py; serve Playwright.
const {chromium} = require('playwright'), fs = require('fs'), path = require('path');
const R = path.resolve(__dirname, '..', '..'), leggi = f => fs.readFileSync(path.join(R, f), 'utf8');
const src = leggi('index.html');
const pezzo = (da, a) => { const i = src.indexOf(da), j = src.indexOf(a, i); if (i < 0 || j < 0) throw new Error('motore delle lingue: non trovo ' + da); return src.slice(i, j); };
const regole = pezzo('var EX=".art,', 'var DATA={}') + pezzo('function pattern(v,d){', 'function apply(lang,inc)');
(async () => {
  const b = await chromium.launch();
  await Promise.all(process.argv.slice(2).map(async lang => {
    const f = path.join(lang, 'index.html'), p = await b.newPage();
    const out = await p.evaluate(({html, d, lang, regole}) => {
      const {EX, BL, RISKY, pattern} = new Function(regole + ';return {EX:EX,BL:BL,RISKY:RISKY,pattern:pattern}')();
      const doc = new DOMParser().parseFromString(html, 'text/html'), N = s => s.replace(/\s+/g, ' ').trim();
      const mark = e => { if (lang === 'ar') { e.setAttribute('dir', 'rtl'); e.dataset.lgdir = '1'; } };
      // parole del testo italiano, per i minuti di lettura (stesso conto di index.html, contatore «· N schede» compreso)
      doc.querySelectorAll('#chi-sono .st-item').forEach(it => { const c = it.children[1]; if (c) it.dataset.nw = (c.textContent.match(/\S+/g) || []).length + (it.querySelector('.book') ? 3 : 0); });
      doc.body.querySelectorAll(BL).forEach(e => { if (e.closest(EX)) return; const t = N(e.textContent); if (!t) return;
        if (e.children.length) { if (d.h[t] && !e.querySelector(RISKY) && !e.id && N(d.h[t].replace(/<[^>]+>/g, '')) !== t) { e.innerHTML = d.h[t]; mark(e); } }
        else if (d.t[t] && d.t[t] !== t && e.childNodes.length === 1 && e.firstChild.nodeType === 3) { const o = e.firstChild.nodeValue; e.firstChild.nodeValue = o.replace(N(o), () => d.t[t]); mark(e); } });
      const w = doc.createTreeWalker(doc.body, NodeFilter.SHOW_TEXT), L = []; let n; while (n = w.nextNode()) L.push(n);
      L.forEach(n => { const p = n.parentElement; if (!p || p.closest(EX)) return; const o = n.nodeValue, t = N(o); if (!t || !/[a-zàèéìòù]/i.test(t)) return;
        let tr = d.t[t] || (d.h[t] && !/</.test(d.h[t]) ? d.h[t] : null); if (!tr) { const q = pattern(t, d); if (q !== t) tr = q; }
        if (tr && tr !== t) { n.nodeValue = o.replace(t, () => tr); mark(p); } });
      doc.body.querySelectorAll('[placeholder],[title],[aria-label]').forEach(e => { if (e.closest(EX)) return; ['placeholder', 'title', 'aria-label'].forEach(a => { const v = e.getAttribute(a); if (!v) return; const t = N(v), tr = d.a[t] || d.t[t]; if (tr && tr !== v) e.setAttribute(a, tr); }); });
      doc.querySelectorAll('#lang-sel option').forEach(o => { if (o.value === lang) o.setAttribute('selected', ''); else o.removeAttribute('selected'); });
      return '<!DOCTYPE html>\n' + doc.documentElement.outerHTML + '\n';
    }, {html: leggi(f), d: JSON.parse(leggi('assets/lingue/' + lang + '.json')), lang, regole});
    fs.writeFileSync(path.join(R, f), out);
  }));
  await b.close(); console.log('pretradotte: ' + process.argv.slice(2).join(' '));
})().catch(e => { console.error(e); process.exit(1); });
