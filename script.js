// bissitarisch – kleine Helfer für Rezeptliste und Rezeptseiten

// Sanftes Scrollen für Anker-Links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        const href = this.getAttribute('href');
        if (href && href !== '#') {
            const target = document.querySelector(href);
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        }
    });
});

/* ---------- Rezeptliste: Suche und Filter ---------- */
(function () {
    const suche = document.getElementById('rezept-suche');
    const chips = document.querySelectorAll('.filter-chips .chip');
    const karten = document.querySelectorAll('.rezepte-overview .rezept-card');
    const leer = document.querySelector('.filter-leer');
    if (!suche || !karten.length) return;

    let filter = 'alle';
    const minuten = karte => {
        const m = karte.querySelector('.rezept-meta')?.textContent.match(/(\d+)\s*Min/);
        return m ? parseInt(m[1], 10) : 999;
    };

    function anwenden() {
        const q = suche.value.trim().toLowerCase();
        let sichtbar = 0;
        karten.forEach(k => {
            const kat = (k.dataset.kat || '').split(' ');
            const passtFilter = filter === 'alle' ||
                (filter === 'schnell' ? minuten(k) <= 40 : kat.includes(filter));
            const passtSuche = !q || k.textContent.toLowerCase().includes(q);
            const zeigen = passtFilter && passtSuche;
            k.hidden = !zeigen;
            if (zeigen) sichtbar++;
        });
        if (leer) leer.hidden = sichtbar > 0;
    }

    chips.forEach(chip => chip.addEventListener('click', () => {
        chips.forEach(c => c.classList.remove('aktiv'));
        chip.classList.add('aktiv');
        filter = chip.dataset.filter;
        anwenden();
    }));
    suche.addEventListener('input', anwenden);

    // Suche aus der Adresszeile übernehmen (?q=…)
    const q = new URLSearchParams(location.search).get('q');
    if (q) { suche.value = q; }
    anwenden();
})();

/* ---------- Rezeptseiten: Portionen, Abhaken, Drucken, Kochmodus ---------- */
(function () {
    const zutatenTitel = [...document.querySelectorAll('.rezept-section h2')]
        .find(h => h.textContent.trim() === 'Zutaten');
    if (!zutatenTitel) return;

    const leiste = document.createElement('div');
    leiste.className = 'rezept-werkzeuge';
    zutatenTitel.after(leiste);

    // Portionsrechner
    const metaText = document.querySelector('.rezept-meta-bar')?.textContent || '';
    const treffer = metaText.match(/(\d+)\s*(Portionen|Personen|Burger|Stück)/);
    const mengen = [...document.querySelectorAll('.zutat-menge')];

    const parse = t => {
        const m = t.trim().match(/^(\d+\s*\/\s*\d+|\d+(?:[.,]\d+)?|½|¼|¾)(.*)$/);
        if (!m) return null;
        let n = m[1].replace(',', '.');
        if (n === '½') n = 0.5; else if (n === '¼') n = 0.25; else if (n === '¾') n = 0.75;
        else if (n.includes('/')) { const [a, b] = n.split('/'); n = a / b; }
        return { wert: parseFloat(n), rest: m[2] };
    };
    const format = (w, rest) => {
        const metrisch = /^\s*(g|kg|ml|l)\b/.test(rest);
        if (metrisch) {
            w = w >= 100 ? Math.round(w / 10) * 10 : w >= 20 ? Math.round(w / 5) * 5 : Math.round(w * 10) / 10;
        } else {
            w = Math.round(w * 4) / 4;
        }
        const ganz = Math.floor(w), bruch = +(w - ganz).toFixed(2);
        const zeichen = { 0.25: '¼', 0.5: '½', 0.75: '¾' }[bruch];
        let text;
        if (!metrisch && zeichen) text = (ganz ? ganz : '') + zeichen;
        else text = String(w).replace('.', ',');
        return text + rest;
    };

    if (treffer && mengen.length) {
        const basis = parseInt(treffer[1], 10);
        const einheit = treffer[2];
        const original = mengen.map(el => parse(el.textContent));
        let anzahl = basis;

        const box = document.createElement('div');
        box.className = 'portionen';
        box.innerHTML = '<span class="portionen-label">Für</span>' +
            '<button type="button" class="portionen-btn" aria-label="Weniger">−</button>' +
            '<output class="portionen-zahl" aria-live="polite"></output>' +
            '<button type="button" class="portionen-btn" aria-label="Mehr">+</button>' +
            '<span class="portionen-label">' + einheit + '</span>';
        leiste.append(box);
        const [minus, plus] = box.querySelectorAll('button');
        const zahl = box.querySelector('output');

        const aktualisieren = () => {
            zahl.textContent = anzahl;
            minus.disabled = anzahl <= 1;
            const f = anzahl / basis;
            mengen.forEach((el, i) => {
                const o = original[i];
                if (o) el.textContent = f === 1 ? format(o.wert, o.rest) : format(o.wert * f, o.rest);
            });
        };
        minus.addEventListener('click', () => { if (anzahl > 1) { anzahl--; aktualisieren(); } });
        plus.addEventListener('click', () => { if (anzahl < 24) { anzahl++; aktualisieren(); } });
        zahl.textContent = anzahl;
        minus.disabled = anzahl <= 1;
    }

    // Drucken
    const druck = document.createElement('button');
    druck.type = 'button';
    druck.className = 'werkzeug-btn';
    druck.textContent = 'Drucken';
    druck.addEventListener('click', () => window.print());
    leiste.append(druck);

    // Kochmodus: Bildschirm bleibt an (nur wenn der Browser es kann)
    if ('wakeLock' in navigator) {
        let sperre = null;
        const koch = document.createElement('button');
        koch.type = 'button';
        koch.className = 'werkzeug-btn';
        koch.textContent = 'Kochmodus';
        koch.title = 'Bildschirm bleibt beim Kochen an';
        koch.setAttribute('aria-pressed', 'false');
        koch.addEventListener('click', async () => {
            try {
                if (sperre) { await sperre.release(); sperre = null; }
                else {
                    sperre = await navigator.wakeLock.request('screen');
                    sperre.addEventListener('release', () => {
                        sperre = null; koch.setAttribute('aria-pressed', 'false'); koch.classList.remove('aktiv');
                    });
                }
                koch.setAttribute('aria-pressed', sperre ? 'true' : 'false');
                koch.classList.toggle('aktiv', !!sperre);
            } catch (e) { /* nicht verfügbar */ }
        });
        leiste.append(koch);
    }

    // Zutaten und Schritte abhaken
    document.querySelectorAll('.zutaten-liste li, .anleitung-liste li').forEach(li => {
        li.classList.add('abhakbar');
        li.tabIndex = 0;
        li.setAttribute('role', 'checkbox');
        li.setAttribute('aria-checked', 'false');
        const umschalten = () => {
            const an = li.classList.toggle('erledigt');
            li.setAttribute('aria-checked', an ? 'true' : 'false');
        };
        li.addEventListener('click', e => { if (!e.target.closest('a')) umschalten(); });
        li.addEventListener('keydown', e => {
            if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); umschalten(); }
        });
    });
    const hinweis = document.createElement('p');
    hinweis.className = 'abhak-hinweis';
    hinweis.textContent = 'Tipp: Antippen hakt Zutaten und Schritte ab.';
    leiste.after(hinweis);
})();
