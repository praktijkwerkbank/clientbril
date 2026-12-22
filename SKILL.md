---
name: clientbril
description: "Builds a small panel of 8 made-up but realistic clients of your practice (coach, therapist, physio, dietitian), grounded in real client phrases, and lets them react to a price, an idea, a name or a text. Light and fast, for sparring: one question gives one page with three sentences, the heaviest objections, the voices that matter and a small test to run with real people this week. Shown as a visual waiting room. Use for 'cliëntbril', 'cliëntenpanel', 'wat vinden mijn cliënten van', 'is mijn prijs goed', 'test mijn aanbod', 'lees mee als cliënt', 'is dit idee de moeite waard', 'client lens', 'client panel', 'test my offer', 'would my clients pay', 'is this idea worth it', 'lente del cliente', 'panel de clientes', 'qué pensarían mis clientes', 'vale la pena esta idea'. Not for a full website scan (praktijkscan) or writing mails. (Nederlands, English, Español)"
license: CC BY 4.0 for the texts, MIT for the script and template (see LICENSE)
metadata:
  author: Jens Kemna, Praktijkwerkbank (praktijkwerkbank.nl)
  version: "2.0.3 (december 2026)"
---

# The Client Lens (Cliëntbril / Lente del cliente)

> **Always talk to the user in their own language** (Dutch, English or Spanish; ask once if unsure). These instructions are in English; profiles, answers and labels follow the user. Read the reference files in the user's language: `referentie/nl/`, `referentie/en/` or `referentie/es/`. Write profiles natively, with local names, prices and healthcare, never translated.

Made by Jens Kemna (praktijkwerkbank.nl). Texts CC BY 4.0, script and template MIT: use and adapt, keep the name and the link.

## What it is, and what it is not

**Eight different clients** of one practice sit in a waiting room and react to whatever the practitioner is unsure about. A sparring partner for small ideas, not research. Two facts shape it:
- **Made-up clients are too kind and too alike.** So the panel is small, every card rests on a real client phrase, two clients sit on **no-chairs**, and the page warns when the panel is suspiciously positive.
- **Made-up clients cannot give real numbers.** No price amounts, averages or percentages as proof; price feel in words. Real numbers come from the test at the end of every question.

## The three modes

- `vraag`: a price, idea, offer name, text or mail. One page.
- `gesprek`: four or five clients disagree, six turns at most, then the same page.
- `oefenen`: role play a first call with one client; afterwards they say where they dropped out.

Details and an example: `02`.

## One question is one page

Every question becomes its own page that fits on one A4. Never stack earlier questions into a new answer. In order:

1. **In short:** three sentences. What the panel says, where it splits, what you learn.
2. **The heaviest objections:** at most three, ranked by weight, not by how often they come up.
3. **Who says what:** every client in one sentence, with their verdict (`ja`, `twijfel`, `nee`) and, for a price, a price word (`te_goedkoop`, `goed`, `duur`, `te_duur`).
4. **Test it this week:** a bet ("at least X of Y do Z within 7 days"), one question about the past for three real clients, the smallest test that costs time or money, and a stop rule with a date.
5. A **critical check** sentence when the panel is very positive (five or more of eight say yes, or nobody says no).

In the chat, say only the three sentences and the bet, then point to the page. The user can ask for more ("ask the no-chairs why"), and you answer that briefly.

## Workflow: a new panel

1. **Privacy first.** In one sentence: never paste names, birth dates, diagnoses or anything else that makes a real client recognisable. For therapists and physios this is professional secrecy.
2. **Intake, four questions, one at a time** (`01`): what you do and for whom; your offer and prices; five literal client phrases; who drops out or never comes. Read the website yourself first and only ask what is missing. No clients or phrases yet? Follow the route in `01` (recognise typical phrases, read public reviews) and mark what is an assumption.
3. **Write eight cards** (`01`). The card describes the person, never the offer: situation, why now, what they tried, their own words, money, what makes them drop out, where they look for help, and one line they google at 2 a.m. Mix: about four core clients, two doubters, one edge case, and optionally one referrer or partner. Two of the eight get `"nee_stoel": true`: they defend the strongest reason not to buy. Spread them on four dimensions (money, stage, earlier help, scepticism).
4. **Recognition round.** Show the eight headlines as a list and ask who is missing. Adjust once.
5. **Build and show** (below), and say how to keep the panel. Then ask what they want to put before the panel first.

## Workflow: an existing panel

The text file `mijn-clientenpanel.md` (or `my-client-panel.md`, `mi-panel-de-clientes.md`) ends with a json block: that block **is** `panel.json`. It normally sits in the project knowledge. Is it not there, ask the user for the file instead of starting over; are there several, use the one with the newest question and say which one you took. Load it, add the new question to `vragen` with today's `datum`, rebuild, and show only the new question's page. If the user corrects a card or adds real phrases, update the card, not the whole panel.

**A number belongs to one person, for good.** Old answers are shown under whoever has that `nr` now. Correcting or sharpening a card keeps its `nr`. Putting a different person on the chair, once there are questions, means: move the old card to `archief` with its own `nr`, and give the new card a `nr` higher than any in `profielen` and `archief`. Never renumber old answers. The script cannot see that you gave an existing number to someone else, so check this yourself.

A panel from version 1 (twenty clients) still builds; offer once to slim it down to eight, keeping old questions readable through `archief`. Clients who stay keep their `nr` and are not in `archief`; new cards start at 21, not at 1.

## Building the visual

Write `panel.json` (schema below).
- **With code:** `python3 scripts/maak_panel.py panel.json <folder>`. It checks the data, prints warnings (too kind, too alike, a card that mentions the offer, a client without an answer, a number that is in both `profielen` and `archief`, assumptions that are not marked, a test block without a date) and stops with an explanation when a field has the wrong type. It writes `clientenpanel.html` (the waiting room with an index of questions), `vragen/NN-....html` (one page per question) and the text file. Fix real warnings before showing anything. A `NOTE` names a page of an older version of a question: tell the user, and only remove it if they agree.
- **Without code:** make one HTML artifact from `assets/clientenpanel-sjabloon.html`. Copy it exactly and replace only `/*PANEL_DATA*/null` with the JSON (first replace every `<` inside that JSON with the six characters `\u003c`, backslash included; otherwise a `</script>` in a text breaks the page). To open on a question, also replace `/*START*/null` with its number. Give the text version as a separate block, ending with the json.

**Keep the panel.** You cannot save the text file in the project yourself, so end every build, the first one and each one after a new question or a corrected card, with this sentence in the user's language: "Put `mijn-clientenpanel.md` in the project knowledge of your project and remove the previous version, so your next conversation starts with this panel." Use the file name of their language. No project? Then they keep the file and add it to the next conversation.

## Humour, in one rule

Humour only in the headline (`kop`) and the 2 a.m. search line: laugh at the situation, never at the person, their pain, body, culture or money. Edge cases and referrers are never the joke. When in doubt, leave it out.

## Boundaries

- No care advice, no diagnosis. Edge cases exist to practise saying no and referring on. Red flags go to the GP today; employers only via occupational health.
- Never invent a competitor price: no source, no price.
- Never present the profiles as real people or data. Every page says: "These are hypotheses, not research."
- Never end with "so do this". End with what to test.

## Data schema (`panel.json`, version 2)

```json
{
  "versie": 2, "taal": "nl", "gemaakt": "2026-11-22", "op_aannames": false,
  "praktijk": {"naam": "Fysiopraktijk De Verzonnen Rug", "wat": "Verzonnen praktijk: fysio voor rug en nek in Zwolle", "aanbod": [{"naam": "Losse behandeling", "prijs": "€45"}]},
  "bronnen": {"eigen": 6, "markt": 3, "herkend": 0},
  "intake": {"Wat en voor wie": "...", "Cliëntzinnen": "..."},
  "profielen": [{
    "nr": 1, "groep": "kern", "nee_stoel": false, "naam": "Marieke", "leeftijd": 41, "rol": "",
    "kop": "...", "situatie": "...", "waarom_nu": "...", "geprobeerd": "...", "zegt": ["a real phrase, lightly reworded"],
    "geld": "...", "haakt_af": "...", "vindt_je": "...", "nachtelijk_googelen": "...",
    "dimensies": {"geld": 30, "fase": 70, "hulp": 20, "scepsis": 80}
  }],
  "vragen": [{
    "werkvorm": "vraag", "datum": "2026-11-22", "vraag": "...", "prijs": 295, "valuta": "€",
    "kort": ["...", "...", "..."],
    "antwoorden": [{"nr": 1, "oordeel": "twijfel", "prijsgevoel": "duur", "waarom": "one sentence in their words"}],
    "bezwaren": ["...", "...", "..."],
    "gesprek": [{"nr": 0, "tekst": "moderator"}, {"nr": 3, "tekst": "..."}],
    "toetsblok": {"weddenschap": "...", "vraag": "...", "minitest": "...", "stopregel": "... by 6 December ..."},
    "anders": "What they could choose instead, free routes included (optional)",
    "controle": "..."
  }],
  "archief": [],
  "prikbord": true
}
```

- `antwoorden`: one per client, never two for the same `nr`; `nvt` for a client who is not at the table.
- `groep`: `kern`, `twijfel`, `rand`, `verwijzer`. `oordeel`: `ja`, `twijfel`, `nee`, `nvt` (not at the table). `prijsgevoel` only for a price.
- `dimensies` 0 to 100: `geld` (every penny counts … price does not matter), `fase` (just happened … for years), `hulp` (never sought help … tried a lot), `scepsis` (believes promises … wants proof). Does a scale fit this practice badly, rename its two ends at the top level of the file, next to `praktijk` (optional, always both ends): `"dimensies": {"geld": {"links": "what 0 means", "rechts": "what 100 means"}}`.
- `zegt`, `kort` and `bezwaren` are always lists, also with one sentence. `true` and `false` without quotes.
- `nr`: one person, for good; never reuse the number of someone who already answered.
- `archief`: dropped profiles that old questions still refer to, each with their own `nr`, which no card in `profielen` has. `prikbord: false` removes the small Praktijkwerkbank poster. Keys stay Dutch; values follow the user.

## Files

`referentie/<taal>/01` intake and cards, `02` the three modes and the page, `03` profession and country. `assets/clientenpanel-sjabloon.html` the waiting room. `scripts/maak_panel.py` checks and builds (standard Python). `voorbeeld/` a worked Dutch example (a made-up physio practice).
