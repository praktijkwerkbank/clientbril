#!/usr/bin/env python3
"""Client Lens / Cliëntbril / Lente del cliente, version 2 (light).

Turns one panel file (panel.json) into:
  - clientenpanel.html        the waiting room: the cards plus an index of questions
  - vragen/NN-....html        one page per question (max one A4), same template
  - mijn-clientenpanel.md / my-client-panel.md / mi-panel-de-clientes.md
                              the text version for the project knowledge of Claude,
                              with the full panel data in a json block at the end

Usage:
  python3 maak_panel.py panel.json [output-folder]
  python3 maak_panel.py panel.json --check      (only validate, write nothing)

Panels from version 1 (twenty profiles, seven axes) still build.
Only uses the Python standard library. MIT licence, Jens Kemna (praktijkwerkbank.nl).
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "assets", "clientenpanel-sjabloon.html")
PLACEHOLDER = "/*PANEL_DATA*/null"
START = "/*START*/null"

GROUPS = ("kern", "twijfel", "rand", "verwijzer")
VERDICTS = ("ja", "twijfel", "nee", "nvt")
MODES2 = ("vraag", "gesprek", "oefenen")
MODES1 = ("panel", "tafel", "oefenen", "meelezen", "prijs", "spiegel", "ideetoets")
DIMS = ("geld", "fase", "hulp", "scepsis")
PRICE_WORDS = ("te_goedkoop", "goed", "duur", "te_duur")
CARD2 = ("situatie", "waarom_nu", "geprobeerd", "geld", "haakt_af", "vindt_je")
CARD_ALL = CARD2 + ("wakker", "bezwaar", "over_de_streep", "schrikt_af")
TB = ("weddenschap", "vraag", "minitest", "stopregel")

LABELS = {
    "nl": {
        "title": "Mijn cliëntenpanel", "practice": "Praktijk", "made": "Gemaakt",
        "note": "Verzonnen profielen. Dit zijn hypotheses, geen onderzoek: toets ze bij echte cliënten.",
        "assumptions": "Let op: dit panel rust op aannames, er waren geen echte cliëntzinnen.",
        "built": "Gebouwd op", "src": {"eigen": "eigen cliëntzinnen", "markt": "zinnen uit openbare reviews en fora", "herkend": "herkende suggesties"},
        "intake": "Wat de praktijkhouder vertelde (intake)", "profiles": "De cliënten", "questions": "Vragen aan het panel",
        "groups": {"kern": "kern", "twijfel": "twijfelaar", "rand": "randgeval", "verwijzer": "verwijzer of beslisser"}, "chair": "nee-stoel",
        "f": {"kop": "In één zin", "situatie": "Situatie", "waarom_nu": "Waarom nu", "geprobeerd": "Al geprobeerd", "zegt": "Zegt letterlijk",
              "geld": "Geld", "haakt_af": "Haakt af op", "vindt_je": "Zoekt hulp via", "nachtelijk_googelen": "Googelt om 2 uur 's nachts",
              "wakker": "Ligt wakker van", "bezwaar": "Grootste bezwaar", "over_de_streep": "Trekt over de streep", "schrikt_af": "Schrikt af",
              "achteraf": "Zegt achteraf", "dimensies": "Staat (0-100)"},
        "dims": {"geld": "geld", "fase": "fase", "hulp": "eerdere hulp", "scepsis": "scepsis"},
        "v": {"ja": "zegt ja", "twijfel": "twijfelt", "nee": "haakt af", "nvt": "n.v.t."},
        "pw": {"te_goedkoop": "verdacht goedkoop", "goed": "prijs voelt goed", "duur": "duur, maar te overwegen", "te_duur": "te duur"},
        "kort": "In het kort", "objections": "Zwaarste bezwaren", "test": "Toets dit bij een echt mens", "anders": "Wat ze ook kunnen kiezen",
        "tb": {"weddenschap": "Weddenschap", "vraag": "Vraag aan drie echte cliënten", "minitest": "Kleinste test", "stopregel": "Stopregel"},
        "check": "Kritische controle", "mod": "Gespreksleider", "years": "jaar", "file": "mijn-clientenpanel.md", "page": "Pagina",
        "archive": "Uit het vorige panel (alleen voor oude vragen)",
        "data": "Paneldata", "datanote": "Niet aanpassen: hiermee bouwt de Cliëntbril de wachtkamer precies zo opnieuw op.",
    },
    "en": {
        "title": "My client panel", "practice": "Practice", "made": "Made",
        "note": "Made-up profiles. These are hypotheses, not research: test them with real clients.",
        "assumptions": "Note: this panel rests on assumptions, there were no real client quotes.",
        "built": "Built on", "src": {"eigen": "quotes from your own clients", "markt": "phrases from public reviews and forums", "herkend": "suggestions you recognised"},
        "intake": "What the practitioner told us (intake)", "profiles": "The clients", "questions": "Questions to the panel",
        "groups": {"kern": "core", "twijfel": "doubter", "rand": "edge case", "verwijzer": "referrer or decider"}, "chair": "no-chair",
        "f": {"kop": "In one line", "situatie": "Situation", "waarom_nu": "Why now", "geprobeerd": "Already tried", "zegt": "In their own words",
              "geld": "Money", "haakt_af": "Drops out on", "vindt_je": "Looks for help through", "nachtelijk_googelen": "Googles at 2 a.m.",
              "wakker": "Lies awake about", "bezwaar": "Biggest objection", "over_de_streep": "What wins them over", "schrikt_af": "What scares them off",
              "achteraf": "Says afterwards", "dimensies": "Stands (0-100)"},
        "dims": {"geld": "money", "fase": "stage", "hulp": "earlier help", "scepsis": "scepticism"},
        "v": {"ja": "says yes", "twijfel": "hesitates", "nee": "walks away", "nvt": "n/a"},
        "pw": {"te_goedkoop": "suspiciously cheap", "goed": "price feels right", "duur": "expensive, but worth considering", "te_duur": "too expensive"},
        "kort": "In short", "objections": "Heaviest objections", "test": "Test this with a real person", "anders": "What they could choose instead",
        "tb": {"weddenschap": "Bet", "vraag": "Ask three real clients", "minitest": "Smallest test", "stopregel": "Stop rule"},
        "check": "Critical check", "mod": "Moderator", "years": "", "file": "my-client-panel.md", "page": "Page",
        "archive": "From the previous panel (only for old questions)",
        "data": "Panel data", "datanote": "Do not edit: the Client Lens uses this to rebuild the waiting room exactly.",
    },
    "es": {
        "title": "Mi panel de clientes", "practice": "Consulta", "made": "Creado",
        "note": "Perfiles inventados. Son hipótesis, no una investigación: compruébalas con clientes reales.",
        "assumptions": "Atención: este panel se basa en suposiciones, no había frases reales de clientes.",
        "built": "Construido con", "src": {"eigen": "frases de tus propios clientes", "markt": "frases de reseñas y foros públicos", "herkend": "sugerencias que reconociste"},
        "intake": "Lo que contó el profesional (entrevista)", "profiles": "Los clientes", "questions": "Preguntas al panel",
        "groups": {"kern": "núcleo", "twijfel": "indeciso", "rand": "caso límite", "verwijzer": "derivador o decisor"}, "chair": "silla del no",
        "f": {"kop": "En una frase", "situatie": "Situación", "waarom_nu": "Por qué ahora", "geprobeerd": "Ya ha probado", "zegt": "Con sus palabras",
              "geld": "Dinero", "haakt_af": "Se va cuando", "vindt_je": "Busca ayuda en", "nachtelijk_googelen": "Busca en Google a las 2 de la mañana",
              "wakker": "Le quita el sueño", "bezwaar": "Mayor objeción", "over_de_streep": "Lo que le convence", "schrikt_af": "Lo que le espanta",
              "achteraf": "Dice después", "dimensies": "Está (0-100)"},
        "dims": {"geld": "dinero", "fase": "fase", "hulp": "ayuda previa", "scepsis": "escepticismo"},
        "v": {"ja": "dice que sí", "twijfel": "duda", "nee": "se va", "nvt": "n/a"},
        "pw": {"te_goedkoop": "sospechosamente barato", "goed": "el precio le parece bien", "duur": "caro, pero se lo pensaría", "te_duur": "demasiado caro"},
        "kort": "En resumen", "objections": "Objeciones de más peso", "test": "Compruébalo con una persona real", "anders": "Lo que también pueden elegir",
        "tb": {"weddenschap": "Apuesta", "vraag": "Pregunta a tres clientes reales", "minitest": "Prueba más pequeña", "stopregel": "Regla para parar"},
        "check": "Control crítico", "mod": "Moderador", "years": "años", "file": "mi-panel-de-clientes.md", "page": "Página",
        "archive": "Del panel anterior (solo para preguntas antiguas)",
        "data": "Datos del panel", "datanote": "No lo edites: la Lente del cliente lo usa para reconstruir la sala de espera tal cual.",
    },
}


def version(d):
    return 2 if (d.get("versie") or 1) >= 2 else 1


def price_word(q, a):
    if a.get("prijsgevoel") in PRICE_WORDS:
        return a["prijsgevoel"]
    b, p = a.get("bedragen"), q.get("prijs")
    if not isinstance(b, dict) or not isinstance(p, (int, float)):
        return None
    if isinstance(b.get("te_duur"), (int, float)) and p >= b["te_duur"]:
        return "te_duur"
    if isinstance(b.get("duur"), (int, float)) and p >= b["duur"]:
        return "duur"
    if isinstance(b.get("te_goedkoop"), (int, float)) and p <= b["te_goedkoop"]:
        return "te_goedkoop"
    return "goed"


def sentences(text):
    return [s for s in re.split(r"(?<=[.!?])\s+", (text or "").strip()) if s]


def validate(d):
    """Return (errors, warnings). Errors stop the build, warnings are quality hints."""
    errors, warnings = [], []
    v2 = version(d) == 2
    if d.get("taal") not in LABELS:
        errors.append("taal must be nl, en or es")
    if not (d.get("praktijk") or {}).get("naam"):
        errors.append("praktijk.naam is missing")
    profs = d.get("profielen") or []
    nrs, known = set(), set()
    for p in d.get("archief") or []:
        known.add(p.get("nr"))
    for p in profs:
        nr, label = p.get("nr"), "profile %s" % p.get("nr")
        if not isinstance(nr, int):
            errors.append("%s: nr must be a whole number" % label)
        elif nr in nrs:
            errors.append("%s: nr used twice" % label)
        nrs.add(nr)
        known.add(nr)
        if p.get("groep") not in GROUPS:
            errors.append("%s: groep must be one of %s" % (label, ", ".join(GROUPS)))
        for k in ("naam", "kop"):
            if not p.get(k):
                errors.append("%s: '%s' is missing" % (label, k))
        if not v2:
            continue
        if not p.get("zegt"):
            warnings.append("%s (%s): no 'zegt'. Every card rests on a real client phrase." % (label, p.get("naam")))
        missing = [k for k in ("situatie", "geprobeerd", "geld", "haakt_af") if not p.get(k)]
        if missing and p.get("groep") != "verwijzer":
            warnings.append("%s (%s): empty fields %s" % (label, p.get("naam"), ", ".join(missing)))
        dm = p.get("dimensies")
        if p.get("groep") != "verwijzer":
            if not isinstance(dm, dict) or any(not isinstance(dm.get(k), (int, float)) for k in DIMS):
                warnings.append("%s: 'dimensies' needs geld, fase, hulp and scepsis (0 to 100)" % label)
        if isinstance(dm, dict) and any(isinstance(x, (int, float)) and not 0 <= x <= 100 for x in dm.values()):
            errors.append("%s: dimensies must be 0 to 100" % label)
        # the card describes the person, never the offer
        offer = []
        for o in (d.get("praktijk") or {}).get("aanbod") or []:
            name = re.sub(r"\s*\(.*?\)", "", o.get("naam", "")).strip()
            name = re.sub(r"^(de|het|een|the|a|an|el|la|los|las|un|una)\s+", "", name, flags=re.I)
            if len(name) >= 5 and ":" not in name:
                offer.append(name)
        text = " ".join(str(p.get(k, "")) for k in CARD_ALL + ("kop", "nachtelijk_googelen")).lower()
        hits = [o for o in offer if o.lower() in text]
        if hits:
            warnings.append("%s (%s): the card mentions your offer (%s). Keep the card about the person; reactions to an offer belong in a question."
                            % (label, p.get("naam"), ", ".join(hits)))
    if v2:
        if profs and not 6 <= len(profs) <= 10:
            warnings.append("found %d profiles, aim for 8 (6 to 10)" % len(profs))
        chairs = sum(1 for p in profs if p.get("nee_stoel"))
        if profs and chairs < 2:
            warnings.append("only %d nee-stoel, give two profiles 'nee_stoel': true" % chairs)
        full = [p for p in profs if isinstance(p.get("dimensies"), dict) and all(isinstance(p["dimensies"].get(k), (int, float)) for k in DIMS)]
        for i in range(len(full)):
            for j in range(i + 1, len(full)):
                gap = sum(abs(full[i]["dimensies"][k] - full[j]["dimensies"][k]) for k in DIMS) / 4
                if gap < 15:
                    warnings.append("profiles %s and %s sit almost on the same spot (avg gap %.0f): sharpen or replace one"
                                    % (full[i]["nr"], full[j]["nr"], gap))
    else:
        if profs and len(profs) != 20:
            warnings.append("version 1 panel with %d profiles (consider moving to version 2: 8 clients)" % len(profs))
    for qi, q in enumerate(d.get("vragen") or []):
        label = "question %d" % (qi + 1)
        if not q.get("vraag"):
            errors.append("%s: 'vraag' is missing" % label)
        wv = q.get("werkvorm")
        if wv and wv not in MODES2 + MODES1:
            warnings.append("%s: unknown werkvorm '%s'" % (label, wv))
        ans = q.get("antwoorden") or []
        for a in ans:
            if a.get("oordeel") not in VERDICTS:
                errors.append("%s: oordeel must be one of %s" % (label, ", ".join(VERDICTS)))
            if a.get("nr") not in known:
                errors.append("%s: answer for unknown profile nr %s (move dropped profiles to 'archief')" % (label, a.get("nr")))
            if a.get("prijsgevoel") is not None and a["prijsgevoel"] not in PRICE_WORDS:
                errors.append("%s: prijsgevoel must be one of %s" % (label, ", ".join(PRICE_WORDS)))
        for t in q.get("gesprek") or []:
            if t.get("nr") not in known and t.get("nr") not in (0, None):
                errors.append("%s: conversation turn for unknown profile nr %s" % (label, t.get("nr")))
            if not t.get("tekst"):
                errors.append("%s: conversation turn without 'tekst'" % label)
        for m in q.get("markt") or []:
            if m.get("prijs") and not m.get("bron"):
                warnings.append("%s: price for '%s' without 'bron'. Never invent a price." % (label, m.get("naam")))
        if not v2 or wv not in MODES2:
            continue
        counted = [a for a in ans if a.get("oordeel") != "nvt"]
        ja = sum(1 for a in counted if a.get("oordeel") == "ja")
        nee = sum(1 for a in counted if a.get("oordeel") == "nee")
        if wv != "oefenen" and len(counted) >= 4 and (ja * 8 >= len(counted) * 5 or nee == 0) and not q.get("controle"):
            warnings.append("%s: %d of %d say yes and %d walk away. Too kind? Let the nee-stoelen speak and note the check in 'controle'."
                            % (label, ja, len(counted), nee))
        kort = q.get("kort") or []
        if not kort:
            warnings.append("%s: no 'kort' (three sentences: what the panel says, where it splits, what you learn)" % label)
        elif len(kort) > 3:
            warnings.append("%s: 'kort' has %d sentences, keep it to three" % (label, len(kort)))
        if len(q.get("bezwaren") or []) > 3:
            warnings.append("%s: more than three objections; keep the three heaviest" % label)
        for a in ans:
            if len(a.get("waarom") or "") > 220:
                warnings.append("%s: answer of %s is long (%d characters); one sentence is enough" % (label, a.get("nr"), len(a["waarom"])))
            if a.get("bedragen"):
                warnings.append("%s: 'bedragen' are not used in version 2; give 'prijsgevoel' in words" % label)
                break
        tb = q.get("toetsblok") or {}
        miss = [k for k in TB if not tb.get(k)]
        if miss:
            warnings.append("%s: toetsblok misses %s" % (label, ", ".join(miss)))
        elif not re.search(r"\d", tb.get("stopregel", "")):
            warnings.append("%s: stopregel without a date or number" % label)
        if wv == "gesprek" and len([t for t in q.get("gesprek") or [] if t.get("nr")]) > 8:
            warnings.append("%s: the conversation has more than 8 turns; keep it short" % label)
    return errors, warnings


def to_html(d, start=None):
    with open(TEMPLATE, encoding="utf-8") as fh:
        tpl = fh.read()
    if PLACEHOLDER not in tpl:
        raise SystemExit("template placeholder not found")
    data = json.dumps(d, ensure_ascii=False)
    # keep the data from ever closing the script tag or opening a comment
    data = data.replace("<", "\\u003c").replace(">", "\\u003e").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    html = tpl.replace(PLACEHOLDER, data, 1)
    if start is not None:
        html = html.replace(START, str(int(start)), 1)
    lang = d.get("taal", "nl")
    return html.replace('<html lang="nl">', '<html lang="%s">' % lang, 1)


def slug(text, n=40):
    s = text.lower()
    for a, b in (("ë", "e"), ("é", "e"), ("è", "e"), ("ï", "i"), ("á", "a"), ("ó", "o"), ("ú", "u"), ("í", "i"), ("ñ", "n"), ("€", "")):
        s = s.replace(a, b)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:n].rstrip("-") or "vraag"


def page_name(i, q):
    return "%02d-%s.html" % (i + 1, slug(q.get("vraag", "")))


def md_profile(p, L):
    age = ""
    if p.get("leeftijd"):
        age = ", %s%s" % (p["leeftijd"], (" " + L["years"]) if L["years"] else "")
    role = (", " + p["rol"]) if p.get("rol") else ""
    tags = [L["groups"].get(p.get("groep"), "")] + ([L["chair"]] if p.get("nee_stoel") else [])
    out = ["### %02d %s%s%s (%s)" % (p.get("nr", 0), p.get("naam", ""), age, role, ", ".join(t for t in tags if t)), ""]
    out.append("- **%s:** %s" % (L["f"]["kop"], p.get("kop", "")))
    for k in ("situatie", "waarom_nu", "geprobeerd"):
        if p.get(k):
            out.append("- **%s:** %s" % (L["f"][k], p[k]))
    if p.get("zegt"):
        out.append("- **%s:** %s" % (L["f"]["zegt"], " ".join('"%s"' % z for z in p["zegt"])))
    for k in ("geld", "haakt_af", "vindt_je", "wakker", "bezwaar", "over_de_streep", "schrikt_af", "nachtelijk_googelen", "achteraf"):
        if p.get(k):
            out.append("- **%s:** %s" % (L["f"][k], p[k]))
    dm = p.get("dimensies")
    if isinstance(dm, dict):
        out.append("- **%s:** %s" % (L["f"]["dimensies"], ", ".join("%s %s" % (L["dims"][k], dm[k]) for k in DIMS if k in dm)))
    out.append("")
    return out


def to_md(d):
    L = LABELS[d.get("taal", "nl")]
    pr = d.get("praktijk") or {}
    out = ["# %s: %s" % (L["title"], pr.get("naam", "")), ""]
    if pr.get("wat"):
        out += ["%s: %s" % (L["practice"], pr["wat"]), ""]
    for o in pr.get("aanbod") or []:
        out.append("- %s%s" % (o.get("naam", ""), (": " + o["prijs"]) if o.get("prijs") else ""))
    if pr.get("aanbod"):
        out.append("")
    if d.get("gemaakt"):
        out += ["%s: %s" % (L["made"], d["gemaakt"]), ""]
    out += ["> " + L["note"], ""]
    if d.get("op_aannames"):
        out += ["> " + L["assumptions"], ""]
    b = d.get("bronnen") or {}
    parts = ["%s %s" % (b[k], L["src"][k]) for k in ("eigen", "markt", "herkend") if b.get(k)]
    if parts:
        out += ["%s %s." % (L["built"], ", ".join(parts)), ""]
    if d.get("intake"):
        out += ["## " + L["intake"], ""]
        for k, v in d["intake"].items():
            out.append("- **%s:** %s" % (k, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)))
        out.append("")
    out += ["## " + L["profiles"], ""]
    for p in d.get("profielen") or []:
        out += md_profile(p, L)
    qs = d.get("vragen") or []
    names = {}
    for p in (d.get("archief") or []) + (d.get("profielen") or []):
        names[p.get("nr")] = p.get("naam")
    if qs:
        out += ["## " + L["questions"], ""]
    for i, q in enumerate(qs):
        head = q.get("vraag", "")
        if q.get("datum"):
            head += " (%s)" % q["datum"]
        out += ["### %d. %s" % (i + 1, head), "", "%s: vragen/%s" % (L["page"], page_name(i, q)), ""]
        kort = q.get("kort") or ([q["geleerd"]] if q.get("geleerd") else [])
        if kort:
            out += ["**%s:** %s" % (L["kort"], " ".join(kort)), ""]
        if q.get("bezwaren"):
            out.append("**%s:**" % L["objections"])
            out += ["%d. %s" % (n, x) for n, x in enumerate(q["bezwaren"][:3], 1)]
            out.append("")
        for t in q.get("gesprek") or []:
            out.append("> **%s:** %s" % (names.get(t.get("nr")) if t.get("nr") else L["mod"], t.get("tekst", "")))
        if q.get("gesprek"):
            out.append("")
        tally = {v: 0 for v in VERDICTS}
        for a in q.get("antwoorden") or []:
            tally[a.get("oordeel", "nvt")] = tally.get(a.get("oordeel", "nvt"), 0) + 1
            if a.get("oordeel") == "nvt" and not a.get("waarom"):
                continue
            pw = price_word(q, a)
            line = "- %s: %s%s." % (names.get(a.get("nr"), a.get("nr")), L["v"].get(a.get("oordeel"), ""), (", " + L["pw"][pw]) if pw else "")
            if a.get("waarom"):
                line += " " + a["waarom"]
            out.append(line)
        out += ["", ", ".join("%s %d" % (L["v"][v], tally[v]) for v in ("ja", "twijfel", "nee") ), ""]
        if q.get("anders"):
            out += ["**%s:** %s" % (L["anders"], q["anders"]), ""]
        tb = q.get("toetsblok") or {}
        if any(tb.get(k) for k in TB):
            out += ["- **%s:** %s" % (L["tb"][k], tb[k]) for k in TB if tb.get(k)]
            out.append("")
        elif q.get("toets"):
            out.append("**%s:**" % L["test"])
            out += ["%d. %s" % (n, x) for n, x in enumerate(q["toets"], 1)]
            out.append("")
        if q.get("controle"):
            out += ["**%s:** %s" % (L["check"], q["controle"]), ""]
    if d.get("archief"):
        out += ["## " + L["archive"], ""]
        out += ["- %02d %s: %s" % (p.get("nr", 0), p.get("naam", ""), p.get("kop", "")) for p in d["archief"]]
        out.append("")
    out += ["## " + L["data"], "", L["datanote"], "", "```json", json.dumps(d, ensure_ascii=False, indent=1), "```"]
    return "\n".join(out).rstrip() + "\n"


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    src = argv[1]
    with open(src, encoding="utf-8") as fh:
        try:
            d = json.load(fh)
        except json.JSONDecodeError as e:
            print("JSON error: %s" % e)
            return 1
    errors, warnings = validate(d)
    for w in warnings:
        print("WARNING: " + w)
    for e in errors:
        print("ERROR: " + e)
    if errors:
        print("Not built. Fix the errors above.")
        return 1
    n_p, n_q = len(d.get("profielen") or []), len(d.get("vragen") or [])
    if len(argv) > 2 and argv[2] == "--check":
        print("OK: version %d, %d profiles, %d questions, %d warnings" % (version(d), n_p, n_q, len(warnings)))
        return 0
    outdir = argv[2] if len(argv) > 2 else os.path.dirname(os.path.abspath(src))
    os.makedirs(outdir, exist_ok=True)
    html_path = os.path.join(outdir, "clientenpanel.html")
    md_path = os.path.join(outdir, LABELS[d.get("taal", "nl")]["file"])
    with open(html_path, "w", encoding="utf-8") as fh:
        fh.write(to_html(d))
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write(to_md(d))
    print("OK: %s" % html_path)
    print("OK: %s" % md_path)
    if n_q:
        qdir = os.path.join(outdir, "vragen")
        os.makedirs(qdir, exist_ok=True)
        for i, q in enumerate(d["vragen"]):
            path = os.path.join(qdir, page_name(i, q))
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(to_html(d, start=i + 1))
            print("OK: %s" % path)
    print("version %d, %d profiles, %d questions, %d warnings" % (version(d), n_p, n_q, len(warnings)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
