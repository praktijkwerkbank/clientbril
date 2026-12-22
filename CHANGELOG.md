# Changelog

## 2.0.3 (22 december 2026)

- BOUWPAKKET zegt nu dat de skill in je eigen Claude-account draait en dat wat je typt naar Anthropic gaat, de maker van Claude, en niet naar Praktijkwerkbank of Jens Kemna; je hoeft hiervoor niets te doen.

## 2.0.2 (22 december 2026)

- Het voorbeeld heet nu Fysiopraktijk De Verzonnen Rug en zegt zelf dat de praktijk verzonnen is. De oude naam leek toevallig op die van een bestaande praktijk.
- In het voorbeeld heeft elke cliënt een eigen zin, en het aantal cliëntzinnen klopt met de intake.
- De uitleg voor wie zonder code werkt is hersteld: een voorgelegde tekst met `</script>` erin maakt de wachtkamer niet meer stuk.
- Claude zegt na elke keer bouwen dat je het tekstbestand in je projectkennis zet en de vorige versie weghaalt.
- Een typefout in `panel.json` geeft een duidelijke melding in plaats van een vastloper of een lege pagina. Getallen in tekstvelden worden gewoon gelezen, en er wordt niets geschreven zolang er een fout in zit.
- `--check` werkt op elke plek in de opdracht en schrijft nooit iets. Een onbekende optie wordt geweigerd.
- Het script meldt oude vraagpagina's die niet meer bij het panel horen. Het wist ze niet.
- Het script waarschuwt nu echt als een stopregel geen datum heeft, en bij een gesprek van meer dan zes beurten.
- De installatie-uitleg volgt het huidige menu van Claude en linkt naar de zip.
- Kleine teksten: "every penny counts" in het Engels, `SECURITY.md` ook in het Spaans, de eigen schaallabels staan in het schema, en een verwijzing naar een bestand dat je niet hebt is weg.
- De waarschuwing dat een kaart je aanbod noemt, werkt nu ook bij namen met een toelichting erachter, zoals "Rugsterk-traject: 8 weken, 6 behandelingen", en kijkt ook naar wat de cliënt letterlijk zegt.
- Het script waarschuwt als een cliënt geen antwoord heeft bij een vraag, en stopt als een cliënt twee antwoorden heeft. De telling op de pagina klopt daardoor met het aantal cliënten.
- Het script waarschuwt als er geen eigen zinnen en geen marktzinnen zijn en het panel toch niet als aanname is gemarkeerd.
- In het voorbeeld over de naam Rugsterk meet de kleinste test nu hetzelfde als de weddenschap en de stopregel.
- In het Spaans staat er geen euro meer in de geldschaal, zodat die ook buiten Spanje klopt.
- Het script meldt het als bij een vraag de werkvorm ontbreekt, verkeerd gespeld is of nog uit versie 1 komt, en als `versie` niet op 2 staat bij een nieuw panel. Eerst sloeg het dan bijna alle controles over zonder iets te zeggen. Oude vragen uit een panel van versie 1 blijven gewoon werken.
- In het voorbeeld over de naam Rugsterk klopt de conclusie nu met de telling, en praten de cliënten in de ik-vorm.
- Het tabblad heet nu naar de wachtkamer of naar de vraag, in de taal van je panel. Eerst stond er altijd "Cliëntenpanel".
- Een nummer hoort nu bij één persoon. Vervang je een cliënt die al vragen heeft beantwoord, dan gaat de oude kaart naar `archief` en krijgt de nieuwe een nieuw nummer. Het script waarschuwt als een nummer dubbel staat. Eerst konden oude antwoorden op naam van de nieuwe cliënt komen.
- Bij één cliënt of één zin staat er nu enkelvoud, zoals "1 verzonnen cliënt", in alle drie de talen.

## 2.0.1 (13 december 2026)

- Nieuw: `BOUWPAKKET.md` (nl, en, es) over wat de skill is, dat hij komt zoals hij is en wie waarvoor verantwoordelijk is, en `SECURITY.md`.
- `LICENSE`: naam en logo vallen uitdrukkelijk niet onder de licenties.
- De werking is niet gewijzigd.

## 2.0.0 (22 november 2026): licht

Na een praktijktest en onderzoek naar verzonnen respondenten (te positief, te veel op elkaar lijkend, geen echte getallen) is de skill lichter en eerlijker gemaakt.

- Acht cliënten in plaats van twintig, met twee nee-stoelen (`nee_stoel`) die de sterkste reden om af te haken verdedigen. Elke kaart rust op een echte cliëntzin.
- De kaart gaat over de persoon, nooit over het aanbod: situatie, waarom nu, geprobeerd, eigen woorden, geld, waar ze afhaken, waar ze hulp zoeken. Reacties op een idee staan alleen bij de vraag. Het script waarschuwt als een kaart je aanbod noemt.
- Vier dimensies (geld, fase, eerdere hulp, scepsis) in plaats van zeven assen en vier denkstijlen.
- Drie werkvormen: vraag, gesprek (hooguit zes beurten) en oefenen. Achter de spiegel, de ideetoets, meelezen en prijsgevoel gaan op in "vraag".
- Elke vraag is één pagina van hooguit één A4: drie zinnen, de drie zwaarste bezwaren, wie wat zegt en een toetsblok (weddenschap, een vraag over het verleden voor drie echte cliënten, de kleinste test, een stopregel met datum). De wachtkamer is een inhoudsopgave; oude vragen lekken niet meer door. Het script schrijft ook `vragen/NN-....html` per vraag.
- Geen nepprecisie meer: geen vier bedragen, geen middelste prijs. Prijsgevoel in woorden (`prijsgevoel`), en een waarschuwing op de pagina als het panel verdacht positief is.
- Intake van tien naar vier vragen. Humor in één regel. Instructies per taal ongeveer twee derde korter.
- Panels van versie 1 bouwen nog steeds; profielen die je weghaalt blijven leesbaar voor oude vragen via `archief`.

## 1.2.0 (22 november 2026)

- Nieuwe werkvorm "Snelle ideetoets" (`ideetoets`): is een idee de moeite waard, welke prijs voelt redelijk, wat kan de cliënt nog meer kiezen (3 tot 5 alternatieven met bron en datum, altijd een gratis route) en een richting bovenaan (doen, bijsturen, niet nu) met wat je eerst toetst. Verzint nooit een prijs. In de wachtkamer als richtingblok en marktlijst.
- De intake is nu de onboarding: zes kernvragen (met de verdeling van je laatste tien cliënten) en vier optionele, bewaard in een `intake`-blok zodat een volgend gesprek niets opnieuw vraagt.
- Route voor wie nog geen cliënten heeft: typische zinnen herkennen, gratis zelf uitzoeken met de zoekfunctie van Claude (eigen site, sitemap, openbare reviews en fora, taal zonder namen), en de rest benoemen als aanname. De wachtkamer toont waarop het panel gebouwd is (`bronnen`).
- Herkenningsronde vóór de wachtkamer: de twintig koppen eerst laten zien en vragen wie er mist.

## 1.1.0 (21 november 2026)

- Vier denkstijlen per cliënt, afgeleid van de debatrollen: doener (pragmatist), vooruitdenker (strateeg), dwarsligger (contrarian) en voeler (cliëntadvocaat). Zichtbaar op de kaartjes en als uitsplitsing per denkstijl bij een panelvraag. Aan tafel zitten altijd alle vier.
- Nieuwe werkvorm "Achter de spiegel": vier adviseurs (pragmatist, strateeg, dwarsligger, cliëntadvocaat) debatteren in twee rondes over wat de praktijkhouder met de uitkomst doet en sluiten af met een concrete conclusie en wat je eerst toetst. In de wachtkamer als donkere band onder de vraag.

## 1.0.0 (21 november 2026)

- Eerste versie. Panel van twintig cliëntprofielen langs zeven assen (12 kern, 4 twijfelaars, 2 randgevallen, 2 verwijzers of beslissers), vijf werkvormen (panel, gesprek aan tafel, kennismaking oefenen, meelezen, prijsgevoel).
- Visuele wachtkamer als HTML (sjabloon met data, werkt offline) en een tekstversie voor de projectkennis, allebei uit één `panel.json` via `scripts/maak_panel.py`, met controle op variatie, verdeling en een te aardig panel.
- Nederlands, Engels en Spaans, elk met eigen voorbeelden, humor en zorgstelsel.
- De wachtkamer toont ook de focusgroep als echt gesprek (gezichten en tekstballonnen), het prijsgevoel per profiel met de middelste redelijke prijs, de kritische controle, een knop om als pdf op te slaan en een prikbord van Praktijkwerkbank (uit te zetten met `prikbord: false`).
- Getest met een proefpraktijk (fysio) en een kritische tweede lezer; de lessen staan als vaste regels in `03` (elke echte zin hooguit twee keer, minstens drie ontevreden afsluiters, geen gestapelde kwetsbaarheden, leeftijd is geen zwakte, zorg die klopt, kijk wie ontbreekt).
