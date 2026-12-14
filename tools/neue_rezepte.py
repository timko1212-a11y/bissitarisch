# Erzeugt die Rezeptseiten der Runde Dezember 2026 aus den Daten unten.
import json, html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent

R = [
 dict(slug="lasagne", name="Lasagne mit Wurst-Statisten", short="Lasagne",
  title="Lasagne mit wenig Fleisch – Linsen-Pilz-Lasagne Rezept",
  desc="Lasagne mit Linsen-Pilz-Ragù und nur 70 g Salsiccia: 90% fleischfrei, voller Geschmack. Für 4 Portionen in 90 Minuten.",
  lead="Die Wurst hat hier keine Hauptrolle, sie ist Statistin. Steht im Hintergrund, sagt nichts, sorgt aber für Atmosphäre. Den Rest erledigen Linsen und Pilze – und das merkt niemand.",
  zeit="90 Minuten", prep=30, cook=60, frei="90%", port="4 Portionen", herkunft="🇮🇹 Italien", cuisine="Italienisch",
  basis=("Das Ragù (90%)", ["1|Zwiebel, fein gewürfelt","1|große Karotte, fein gewürfelt","200g|Champignons, fein gehackt","2|Knoblauchzehen","100g|rote Linsen (trocken)","1 EL|Tomatenmark","500g|passierte Tomaten","150ml|Wasser","1 TL|Oregano","|Salz, Pfeffer, 1 Prise Zucker"]),
  fleisch=("Die Statistin (10%)", ["70g|grobe Bratwurst oder Salsiccia, aus der Haut gedrückt"]),
  extra=("Béchamel & Schichten", ["35g|Butter","35g|Mehl","500ml|Milch","|Muskatnuss","8|Lasagneblätter (ohne Vorkochen), Form ca. 20 × 25 cm","70g|Mozzarella oder Bergkäse, gerieben","20g|Parmesan"]),
  steps=[("Wurst anbraten","Die Wurstmasse in einem großen Topf krümelig anbraten. Sie gibt Fett und Würze ab – mehr wird von ihr nicht verlangt."),
   ("Gemüse dazu","Zwiebel, Karotten und Pilze dazugeben und 8–10 Minuten braten, bis das Wasser der Pilze verdampft ist. Knoblauch und Tomatenmark kurz mitrösten."),
   ("Ragù köcheln","Linsen, passierte Tomaten, Wasser und Oregano einrühren. 15–20 Minuten leise köcheln, bis die Linsen weich sind. Mit Salz, Pfeffer und einer Prise Zucker abschmecken."),
   ("Béchamel","Butter schmelzen, Mehl einrühren, nach und nach die Milch dazugeben und unter Rühren 5 Minuten köcheln. Mit Salz und Muskat würzen."),
   ("Schichten","Etwas Ragù in die Form, dann Blätter, Ragù, Béchamel – drei Lagen. Oben Béchamel und Käse."),
   ("Backen","Bei 180 °C Umluft 35–40 Minuten backen, bis die Oberfläche goldbraun ist. 10 Minuten ruhen lassen, sonst wird es ein Lasagne-Erdrutsch.")],
  tipp="Die Pilze sehr fein hacken (oder im Blitzhacker zerkleinern). Dann übernehmen sie die Rolle des Faschierten so überzeugend, dass die Wurst sich fragt, warum sie überhaupt engagiert wurde."),
 dict(slug="kartoffelsuppe", name="Kartoffelsuppe mit Speck-Cameo", short="Kartoffelsuppe",
  title="Kartoffelsuppe Rezept mit wenig Speck – cremig & einfach",
  desc="Cremige Kartoffelsuppe mit Karotten, Sellerie und Lauch. Der Speck kommt nur als knuspriges Topping: 95% fleischfrei, in 40 Minuten.",
  lead="Früher schwammen hier Würstel. Heute hat der Speck nur einen Cameo-Auftritt: kurz, knusprig, ganz oben. Wie Hitchcock in seinen eigenen Filmen.",
  zeit="40 Minuten", prep=15, cook=25, frei="95%", port="4 Portionen", herkunft="🇦🇹 Österreich/Deutschland", cuisine="Deutsch",
  basis=("Die Suppe (95%)", ["1 kg|mehligkochende Kartoffeln, gewürfelt","2|Karotten, gewürfelt","150g|Knollensellerie, gewürfelt","1 Stange|Lauch, in Ringen","1|Zwiebel, gewürfelt","1 l|Gemüsebrühe","100ml|Schlagobers (Sahne)","1 TL|Majoran, getrocknet","|Muskatnuss, Salz, Pfeffer","1 Bund|Schnittlauch"]),
  fleisch=("Der Cameo (5%)", ["50g|Speckwürfel"]),
  extra=None,
  steps=[("Speck auslassen","Speckwürfel im Suppentopf ohne Öl knusprig braten, herausnehmen und beiseitestellen. Das Fett bleibt im Topf – das ist sein eigentlicher Beitrag."),
   ("Gemüse anschwitzen","Zwiebel und Lauch im Speckfett 3 Minuten anschwitzen. Kartoffeln, Karotten und Sellerie dazugeben."),
   ("Kochen","Mit Brühe aufgießen, Majoran dazu, zugedeckt 20 Minuten köcheln, bis alles weich ist."),
   ("Halb pürieren","Etwa die Hälfte der Suppe pürieren, den Rest stückig lassen. So wird sie cremig, ohne Babybrei zu sein."),
   ("Verfeinern","Obers einrühren, mit Salz, Pfeffer und Muskat abschmecken."),
   ("Servieren","In Teller füllen, Speck und Schnittlauch darüberstreuen. Auftritt Speck – und schon wieder vorbei.")],
  tipp="Ein Spritzer Essig am Schluss macht die Suppe frischer. Für die komplett vegetarische Variante den Speck durch geröstete Brotwürfel mit Rauchpaprika ersetzen – merkt fast niemand."),
 dict(slug="gefuellte-paprika", name="Gefüllte Paprika mit Faschiertem auf Probe", short="Gefüllte Paprika",
  title="Gefüllte Paprika mit wenig Hackfleisch – Reis & Feta Rezept",
  desc="Gefüllte Paprika mit Reis, Zucchini, Feta und nur 150 g Faschiertem in Tomatensauce. 90% fleischfrei, für 4 Portionen.",
  lead="Das Faschierte ist hier auf Probe angestellt. Reis, Zucchini und Feta machen die eigentliche Arbeit – und am Ende fragt keiner, wer was beigetragen hat.",
  zeit="60 Minuten", prep=20, cook=40, frei="90%", port="4 Portionen", herkunft="🇭🇺 Ungarn/Balkan", cuisine="Ungarisch",
  basis=("Die Füllung (90%)", ["4|große Paprika (bunt gemischt)","120g|Langkornreis (roh)","1|Zwiebel, fein gewürfelt","1|kleine Zucchini, fein gewürfelt","100g|Feta, zerbröselt","1 TL|Paprikapulver edelsüß","1 TL|Oregano","1/2 Bund|Petersilie","|Salz, Pfeffer"]),
  fleisch=("Auf Probe (10%)", ["150g|gemischtes Faschiertes (Hackfleisch)"]),
  extra=("Die Sauce", ["400g|stückige Tomaten (Dose)","200ml|passierte Tomaten","1|Knoblauchzehe, gepresst","1 TL|Zucker"]),
  steps=[("Reis vorkochen","Reis in Salzwasser 10 Minuten vorkochen (er gart im Ofen fertig), abgießen."),
   ("Füllung braten","Faschiertes krümelig anbraten, Zwiebel und Zucchini 5 Minuten mitbraten. Mit Paprikapulver, Oregano, Salz und Pfeffer würzen."),
   ("Mischen","Reis, Feta und gehackte Petersilie unter die Pfannenmischung heben."),
   ("Paprika füllen","Deckel der Paprika abschneiden, Kerne entfernen, Paprika füllen und Deckel wieder aufsetzen."),
   ("Sauce","Stückige und passierte Tomaten mit Knoblauch, Zucker und Salz in einer Auflaufform verrühren, Paprika hineinsetzen."),
   ("Backen","Zugedeckt (Deckel oder Alufolie) bei 200 °C Ober-/Unterhitze 25 Minuten backen, dann offen weitere 15 Minuten, bis die Paprika weich und leicht gebräunt sind.")],
  tipp="Wer die Probezeit des Faschierten beenden will: 150 g Faschiertes durch eine Dose abgetropfte Kichererbsen (grob zerdrückt) ersetzen. Der Feta hält die Füllung trotzdem saftig."),
 dict(slug="linseneintopf", name="Linseneintopf mit Wurst-Delegation", short="Linseneintopf",
  title="Linseneintopf mit wenig Wurst – deftiges Rezept",
  desc="Deftiger Linseneintopf mit Kartoffeln, Karotten und Sellerie. Eine einzige Wurst für den ganzen Topf: 95% fleischfrei, in 50 Minuten.",
  lead="Früher kamen pro Teller zwei Würstel. Heute schickt der Fleischsektor genau eine Wurst als Delegation – für den ganzen Topf. Sie wird höflich empfangen und gerecht aufgeteilt.",
  zeit="50 Minuten", prep=15, cook=35, frei="95%", port="4 Portionen", herkunft="🇩🇪 Deutschland", cuisine="Deutsch",
  basis=("Der Eintopf (95%)", ["250g|Tellerlinsen (braun, trocken)","1|Zwiebel, gewürfelt","2|Karotten, gewürfelt","150g|Knollensellerie, gewürfelt","300g|festkochende Kartoffeln, gewürfelt","1 EL|Tomatenmark","1,2 l|Gemüsebrühe","1|Lorbeerblatt","2 EL|Apfel- oder Rotweinessig","1 TL|Senf","|Salz, Pfeffer, Petersilie"]),
  fleisch=("Die Delegation (5%)", ["1|Mettwurst oder Rauchwurst (ca. 100 g), in Scheiben"]),
  extra=None,
  steps=[("Anrösten","Zwiebel in etwas Öl glasig dünsten, Karotten und Sellerie 3 Minuten mitbraten, Tomatenmark kurz mitrösten."),
   ("Linsen dazu","Linsen abspülen, mit Brühe und Lorbeerblatt in den Topf geben. Aufkochen und 15 Minuten köcheln."),
   ("Kartoffeln","Kartoffeln dazugeben und weitere 15–20 Minuten köcheln, bis Linsen und Kartoffeln weich sind."),
   ("Delegation empfangen","Wurstscheiben in den letzten 5 Minuten im Eintopf erwärmen. Sie gibt Rauch ab, mehr braucht es nicht."),
   ("Abschmecken","Lorbeerblatt entfernen. Mit Essig, Senf, Salz und Pfeffer kräftig abschmecken – der Essig ist Pflicht, nicht Kür."),
   ("Servieren","Mit Petersilie bestreuen. Jede Portion bekommt ein paar Wurstscheiben. Gerecht verteilt, wie es sich für eine Delegation gehört.")],
  tipp="Der Eintopf schmeckt am nächsten Tag noch besser. Beim Aufwärmen etwas Wasser dazugeben, weil die Linsen nachquellen – und noch einmal mit einem Schuss Essig wachküssen."),
 dict(slug="burger", name="Burger mit Bohnen-Bodyguard", short="Burger",
  title="Burger mit wenig Fleisch – Bohnen-Rind-Patty Rezept",
  desc="Saftiger Burger mit Patty aus Kidneybohnen, Pilzen und nur 120 g Rind für 4 Burger. 85% fleischfrei, in 40 Minuten.",
  lead="Das Rind will auf die Bühne. Die Bohnen stellen sich als Bodyguards drum herum und sorgen dafür, dass es nicht zu viel Raum einnimmt. Ergebnis: ein Patty, das saftiger ist als das Original.",
  zeit="40 Minuten", prep=25, cook=15, frei="85%", port="4 Burger", herkunft="🇺🇸 USA", cuisine="Amerikanisch",
  basis=("Die Bodyguards (Patty-Basis)", ["1 Dose|Kidneybohnen (250 g abgetropft)","150g|Champignons, fein gehackt","60g|zarte Haferflocken","1|Ei","1|kleine Zwiebel, sehr fein gewürfelt","1 TL|geräuchertes Paprikapulver","1 TL|Sojasauce","|Salz, Pfeffer"]),
  fleisch=("Der Star (im Patty)", ["120g|Rinderfaschiertes"]),
  extra=("Zum Belegen", ["4|Burgerbrötchen","4 Scheiben|Cheddar","4 Blätter|Salat","1|Tomate, in Scheiben","1/2|rote Zwiebel, in Ringen","|Essiggurken, Ketchup, Senf"]),
  steps=[("Pilze anbraten","Pilze in einer Pfanne braten, bis ihr Wasser komplett verdampft ist. Abkühlen lassen – zu nasse Pilze lassen das Patty zerfallen."),
   ("Bohnen zerdrücken","Bohnen gut abtropfen, trocken tupfen und mit einer Gabel grob zerdrücken. Ein paar ganze Stücke dürfen bleiben."),
   ("Masse mischen","Bohnen, Pilze, Haferflocken, Ei, Zwiebel, Rinderfaschiertes, Paprikapulver, Sojasauce, Salz und Pfeffer verkneten. 10 Minuten ruhen lassen."),
   ("Formen","Vier Patties formen, etwa 2 cm dick. Mit dem Daumen eine kleine Mulde in die Mitte drücken, damit sie flach bleiben."),
   ("Braten","In etwas Öl bei mittlerer Hitze pro Seite 4–5 Minuten braten. Erst wenden, wenn sich eine Kruste gebildet hat. Kurz vor Schluss Cheddar darauflegen und schmelzen lassen."),
   ("Bauen","Brötchen anrösten, mit Sauce, Salat, Patty, Tomate, Zwiebel und Gurken belegen. Der Star ist auf der Bühne – die Bodyguards sieht man nicht, aber man schmeckt sie.")],
  tipp="Die Patties lassen sich gut vorbereiten: geformt und mit Backpapier getrennt im Kühlschrank einen Tag aufbewahren. So halten sie beim Braten auch besser zusammen."),
 dict(slug="okonomiyaki", name="Okonomiyaki mit Speck auf Durchreise", short="Okonomiyaki",
  title="Okonomiyaki Rezept – japanischer Kohl-Pfannkuchen mit wenig Speck",
  desc="Okonomiyaki: japanischer Kohl-Pfannkuchen mit hausgemachter Sauce aus Supermarkt-Zutaten. Speck nur obenauf, 95% fleischfrei, für 2 Personen in 30 Minuten.",
  lead="In Osaka ist das Streetfood, bei uns ein Weißkohl, der endlich Karriere macht. Der Speck ist nur auf Durchreise: ein paar Streifen obenauf, kurz knusprig, dann ist er weiter.",
  zeit="30 Minuten", prep=10, cook=20, frei="95%", port="2 Portionen", herkunft="🇯🇵 Japan", cuisine="Japanisch",
  basis=("Der Pfannkuchen (95%)", ["300g|Weißkohl (ca. ¼ Kopf), sehr fein geschnitten","1|Karotte, fein geraspelt","3|Frühlingszwiebeln, in Ringen (Weiß und Grün getrennt)","100g|Mehl","100ml|Wasser oder Gemüsebrühe","2|Eier","1 TL|Sojasauce","1 EL|Öl zum Braten"]),
  fleisch=("Auf Durchreise (5%)", ["4 Scheiben|Frühstücksspeck (ca. 40 g)"]),
  extra=("Okonomi-Sauce & Topping", ["2 EL|Ketchup","1 EL|Worcestersauce","1 TL|Sojasauce","1 TL|Honig oder Zucker","2 EL|Mayonnaise","1 TL|Sesam (optional)"]),
  steps=[("Teig rühren","Mehl, Wasser, Eier und Sojasauce zu einem glatten Teig verrühren. Er darf ziemlich dick sein."),
   ("Kohl unterheben","Kohl, Karotte und das Weiße der Frühlingszwiebeln unterheben. Es sieht nach zu viel Kohl und zu wenig Teig aus – genau richtig."),
   ("Braten","Öl in einer beschichteten Pfanne bei mittlerer Hitze erhitzen. Die Hälfte der Masse rund und etwa 2 cm dick hineinsetzen, 2 Speckscheiben obenauf legen. 5–6 Minuten braten, bis die Unterseite goldbraun ist."),
   ("Wenden","Mit Hilfe eines Tellers wenden (Speck jetzt unten) und weitere 5–6 Minuten braten, bis der Speck knusprig und der Kohl gar ist. Mit der zweiten Hälfte genauso."),
   ("Sauce","Ketchup, Worcestersauce, Sojasauce und Honig verrühren."),
   ("Servieren","Pfannkuchen mit der Sauce bestreichen, Mayonnaise in dünnen Streifen darüberziehen, mit Frühlingszwiebel-Grün und Sesam bestreuen. Sofort essen.")],
  tipp="„Okonomi“ heißt „wie man es mag“: Reste wie Pilze, Mais oder Lauch dürfen mit in den Teig. Japanische Mayonnaise gibt es im Asia-Laden, normale Mayonnaise funktioniert aber genauso – Hauptsache, die Streifen sind dünn."),
 dict(slug="sloppy-joes", name="Sloppy Joes mit Linsen undercover", short="Sloppy Joes",
  title="Sloppy Joes Rezept mit Linsen und wenig Hackfleisch",
  desc="Amerikanische Sloppy Joes mit Linsen, Pilzen und nur 120 g Hackfleisch für 4 Personen. 90% fleischfrei, mit schnellem Krautsalat, in 35 Minuten.",
  lead="Der amerikanische Kantinen-Klassiker: saftig, klebrig, unmöglich ordentlich zu essen. Unsere Linsen arbeiten undercover – sie tarnen sich als Hackfleisch, und niemand am Tisch fliegt auf.",
  zeit="35 Minuten", prep=10, cook=25, frei="90%", port="4 Portionen", herkunft="🇺🇸 USA", cuisine="Amerikanisch",
  basis=("Die Füllung (90%)", ["1|Zwiebel, fein gewürfelt","1|rote Paprika, fein gewürfelt","150g|Champignons, fein gehackt","1|Knoblauchzehe","120g|rote Linsen (trocken)","300ml|Wasser","200g|passierte Tomaten","1 EL|Tomatenmark","3 EL|Ketchup","1 EL|Worcestersauce","1 TL|Senf","1 TL|brauner Zucker","1 TL|geräuchertes Paprikapulver","|Salz, Pfeffer"]),
  fleisch=("Der Verbindungsmann (10%)", ["120g|Rinderfaschiertes (Hackfleisch)"]),
  extra=("Zum Servieren & Krautsalat", ["4|Burgerbrötchen","200g|Weißkohl, fein gehobelt","1|Karotte, geraspelt","2 EL|Mayonnaise","1 EL|Joghurt","1 TL|Essig","|Salz, 1 Prise Zucker","|Essiggurken (optional)"]),
  steps=[("Anbraten","Faschiertes in etwas Öl krümelig anbraten. Zwiebel, Paprika und Pilze dazugeben und 5 Minuten mitbraten, bis die Pilze ihr Wasser verloren haben."),
   ("Würzen","Knoblauch und Tomatenmark kurz mitrösten."),
   ("Linsen dazu","Linsen, Wasser, passierte Tomaten, Ketchup, Worcestersauce, Senf, Zucker und Paprikapulver einrühren. 15–20 Minuten offen köcheln, bis die Linsen zerfallen und alles dick und saftig ist. Mit Salz und Pfeffer abschmecken."),
   ("Krautsalat","Währenddessen Kohl und Karotte mit Mayonnaise, Joghurt, Essig, Salz und einer Prise Zucker vermischen und kurz durchziehen lassen."),
   ("Brötchen","Brötchen aufschneiden und mit der Schnittfläche in einer Pfanne oder im Toaster anrösten."),
   ("Servieren","Füllung großzügig auf die Brötchen geben, Krautsalat daneben oder obendrauf. Servietten bereitlegen – sloppy ist hier Programm.")],
  tipp="Rote Linsen zerfallen beim Kochen und binden die Sauce – genau das macht die Füllung so typisch „sloppy“. Reste schmecken am nächsten Tag als Nudelsauce oder auf Ofenkartoffeln.")
]

NAV = '<nav class="nav"><div class="nav-container"><a href="index.html" class="logo">bissitarisch</a><div class="nav-links"><a href="rezepte.html">Rezepte</a><a href="ueber.html">Über</a></div></div></nav>'
FOOT = '<footer class="footer"><div class="footer-container"><div class="footer-content"><div class="footer-brand"><p class="footer-logo">bissitarisch</p><p class="footer-tagline">Fleisch als Gewürz, nicht als Gewohnheit.</p></div><div class="footer-links"><div class="footer-col"><h4>Navigation</h4><ul><li><a href="index.html">Startseite</a></li><li><a href="rezepte.html">Rezepte</a></li><li><a href="ueber.html">Über uns</a></li></ul></div><div class="footer-col"><h4>Rechtliches</h4><ul><li><a href="impressum.html">Impressum</a></li><li><a href="datenschutz.html">Datenschutz</a></li></ul></div></div></div><div class="footer-bottom"><p>&copy; 2026 bissitarisch.de · Alle Rechte vorbehalten</p></div></div></footer>'
e = html.escape

def liste(cat, cls=""):
    h, items = cat
    lis = []
    for it in items:
        m, n = it.split("|", 1)
        lis.append(f'<li>{f"<span class=\"zutat-menge\">{e(m)}</span>" if m else ""}<span class="zutat-name">{e(n)}</span></li>')
    return f'<div class="zutat-kategorie{cls}"><h3>{e(h)}</h3>\n                <ul class="zutaten-liste">\n                    ' + "\n                    ".join(lis) + "\n                </ul>\n            </div>"

for i, r in enumerate(R):
    others = [o for o in R if o is not r][:2]
    ingr = [f"{it.split('|')[0]} {it.split('|')[1]}".strip() for c in (r["basis"], r["fleisch"], r["extra"]) if c for it in c[1]]
    ld = {"@context": "https://schema.org/", "@type": "Recipe", "name": r["name"],
          "image": f"https://bissitarisch.de/images/{r['slug']}.jpg", "description": r["desc"],
          "keywords": f"{r['short'].lower()}, wenig fleisch, flexitarisch, fleischarmes rezept",
          "author": {"@type": "Organization", "name": "bissitarisch"},
          "prepTime": f"PT{r['prep']}M", "cookTime": f"PT{r['cook']}M", "totalTime": f"PT{r['prep']+r['cook']}M",
          "recipeYield": r["port"], "recipeCategory": "Hauptgericht", "recipeCuisine": r["cuisine"],
          "recipeIngredient": ingr,
          "recipeInstructions": [{"@type": "HowToStep", "name": t, "text": x} for t, x in r["steps"]]}
    steps = "\n                ".join(f"<li><h4>{e(t)}</h4><p>{e(x)}</p></li>" for t, x in r["steps"])
    page = f'''<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{e(r["title"])} | bissitarisch</title>
    <meta name="description" content="{e(r["desc"])}">
    <link rel="canonical" href="https://bissitarisch.de/{r["slug"]}.html">
    <meta property="og:title" content="{e(r["name"])} | bissitarisch">
    <meta property="og:image" content="https://bissitarisch.de/images/{r["slug"]}.jpg">
    <link rel="stylesheet" href="fonts/fonts.css">
    <link rel="stylesheet" href="styles.css?v=2">
    <link rel="stylesheet" href="rezept-styles.css?v=2">
    <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
    </script>
</head>
<body>
    {NAV}
    <section class="rezept-hero"><div class="rezept-hero-container">
        <div class="rezept-breadcrumb"><a href="index.html">Home</a> → <a href="rezepte.html">Rezepte</a> → {e(r["short"])}</div>
        <h1>{e(r["name"])}</h1>
        <p class="rezept-lead">{e(r["lead"])}</p>
        <div class="rezept-meta-bar">
            <div class="meta-item"><span class="meta-icon">🕐</span><span>{r["zeit"]}</span></div>
            <div class="meta-item"><span class="meta-icon">🥩</span><span>{r["frei"]} fleischfrei</span></div>
            <div class="meta-item"><span class="meta-icon">👥</span><span>{r["port"]}</span></div>
            <div class="meta-item"><span class="meta-icon">{r["herkunft"].split(" ",1)[0]}</span><span>{e(r["herkunft"].split(" ",1)[1])}</span></div>
        </div>
        <figure class="rezept-foto">
            <img src="images/{r["slug"]}.jpg" alt="{e(r["short"])} mit wenig Fleisch – {e(r["name"])}" width="1024" height="688">
            <figcaption>Bild KI-generiert</figcaption>
        </figure>
    </div></section>
    <section class="rezept-content"><div class="rezept-container"><div class="rezept-main">
        <div class="rezept-section"><h2>Zutaten</h2>
            {liste(r["basis"])}
            {liste(r["fleisch"], " zutat-kategorie-fleisch")}
            {liste(r["extra"]) if r["extra"] else ""}
        </div>
        <div class="rezept-section"><h2>Zubereitung</h2>
            <ol class="anleitung-liste">
                {steps}
            </ol>
        </div>
        <div class="rezept-tipp"><h3>Bissitarisch Tipp</h3>
            <p>{e(r["tipp"])}</p>
        </div>
    </div>
    <aside class="rezept-sidebar">
        <div class="sidebar-card"><h3>Mehr Rezepte</h3><ul class="mehr-rezepte">
            {"".join(f'<li><a href="{o["slug"]}.html">{e(o["short"])}</a></li>' for o in others)}
            <li><a href="rezepte.html">Alle Rezepte →</a></li>
        </ul></div>
    </aside>
    </div></section>
    {FOOT}
    <script src="script.js"></script>
</body>
</html>
'''
    (ROOT / f"{r['slug']}.html").write_text(page, encoding="utf-8")
    print("geschrieben", r["slug"])

# Karten-Schnipsel für Übersicht
cards = []
for r in R:
    cards.append(f'<article class="rezept-card"><div class="rezept-image"><img src="images/{r["slug"]}.jpg" alt="{e(r["name"])}" loading="lazy"><span class="rezept-badge">Neu</span></div><div class="rezept-content"><h3><a href="{r["slug"]}.html">{e(r["name"])}</a></h3><p>{e(r["lead"].split(". ")[0].rstrip(".") + ".")}</p><div class="rezept-meta"><span>{r["zeit"].replace("Minuten","Min")}</span><span>{r["frei"]} fleischfrei</span></div></div></article>')
(ROOT / "tools" / "karten.html").write_text("\n\n        ".join(cards), encoding="utf-8")
