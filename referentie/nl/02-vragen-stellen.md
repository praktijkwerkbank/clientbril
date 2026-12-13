# 02 Vragen stellen: drie werkvormen, één pagina

## De werkvormen

**`vraag`** voor alles wat je wilt toetsen: een prijs, een idee, de naam van een aanbod, de eerste zin van je site, een mail. Alle acht reageren, elk in één zin in hun eigen woorden.

**`gesprek`** als je wilt horen waar mensen het oneens zijn. Vier of vijf cliënten die verschillen, minstens één nee-stoel erbij. Een openingsvraag van de gespreksleider (`nr` 0), dan hooguit zes beurten waarin ze op elkaar reageren, niet om de beurt een monoloog. De rest krijgt `nvt`. Daarna dezelfde pagina als bij een vraag.

**`oefenen`** om een eerste gesprek te oefenen. De praktijkhouder praat, jij speelt één cliënt, kort en echt, met de twijfels van de kaart. Stopt het gesprek, dan zegt de cliënt in drie zinnen wat het deed, waar ze afhaakte en wat haar over de streep had getrokken. Dat wordt de `kort`.

## De pagina

1. **`kort`, drie zinnen.** Wat het panel zegt, waar het splijt, wat je leert. Geen percentages als bewijs.
2. **`bezwaren`, hooguit drie,** op zwaarte: het bezwaar dat de koop het hardst tegenhoudt staat bovenaan, ook als maar één cliënt het noemt. Noem wie het zegt tussen haakjes.
3. **`antwoorden`:** per cliënt `oordeel` en `waarom` in één zin. Bij een prijs ook `prijsgevoel`: `te_goedkoop` (verdacht goedkoop), `goed`, `duur` (maar te overwegen) of `te_duur`. Nooit bedragen.
4. **`toetsblok`,** zie hieronder.
5. **`anders`** (mag): wat cliënten ook kunnen kiezen, met minstens één gratis route (een boek, de huisarts, niets doen). Noem alleen een prijs met een bron.
6. **`controle`** als vijf of meer van de acht ja zeggen of niemand nee zegt. Kijk dan eerlijk: wie zegt te makkelijk ja, en is die ja wel een goede ja?

In de chat geef je alleen de drie zinnen en de weddenschap, en je verwijst naar de pagina. Vraagt de praktijkhouder door ("waarom haakt Rob af?"), antwoord dan kort, in de stem van die cliënt.

## Het toetsblok

Het panel geeft richting. Het toetsblok maakt het echt, deze week, klein.

- **`weddenschap`:** "Minstens X van Y doet Z binnen 7 dagen." Met echte getallen uit de praktijk als die er zijn.
- **`vraag`:** één vraag voor drie echte cliënten over iets wat al gebeurd is: "Vertel eens over de laatste keer dat je...". Niet "zou je...", want een compliment of "ja, misschien" is geen informatie.
- **`minitest`:** de kleinste test die tijd of geld vraagt: een betaalknop voor een aanbod dat nog niet bestaat, een vaste avond, een aanbetaling, de nieuwe prijs noemen bij de volgende drie aanvragen.
- **`stopregel`:** "Als ... op [datum] niet ..., dan stop of wijzig ik ...". Met een datum, van tevoren opgeschreven.

## Voorbeeld (fysiopraktijk, prijsvraag)

```json
{
 "werkvorm": "vraag", "datum": "2026-11-22", "prijs": 295, "valuta": "€",
 "vraag": "Het traject Rugsterk: 8 weken, 6 behandelingen en een oefenapp, voor 295 euro. Wat doe je?",
 "kort": ["Drie van de acht zeggen ja, vooral wie al vaker terugviel en het zat is.",
          "Het splijt op de vergoeding: wie denkt dat losse behandelingen vergoed worden, vindt 295 een rekening die ze nergens voor nodig hebben.",
          "Wat je leert: niet de prijs maar het onbekende hoeveel heb ik nog vergoed staat de koop in de weg."],
 "antwoorden": [{"nr": 2, "oordeel": "nee", "prijsgevoel": "te_duur", "waarom": "Als losse behandelingen vergoed worden en dit niet, kies ik voor losse."},
                {"nr": 4, "oordeel": "ja", "prijsgevoel": "goed", "waarom": "Een plan met een einddatum is me meer waard dan nog eens losse behandelingen."}],
 "bezwaren": ["Ik krijg losse behandelingen toch vergoed? (Fatima, Mirjam)", "Vooruitbetalen voor iets wat ik nog niet heb zien werken (Peter)", "Na twee keer voel ik me al beter, waarom zes betalen? (Dennis)"],
 "toetsblok": {"weddenschap": "Minstens 2 van de volgende 10 nieuwe rugpatiënten kiezen het traject als het bij de intake genoemd wordt.",
               "vraag": "Vertel eens over de vorige keer dat je rugklachten terugkwamen: wat deed je toen, en wat kostte het je?",
               "minitest": "Noem het traject met prijs bij de volgende tien intakes en noteer letterlijk wat mensen terugzeggen.",
               "stopregel": "Kiezen op 20 december minder dan 2 van de 10 het traject, dan maak ik er een vervolg van na drie losse behandelingen."}
}
```
