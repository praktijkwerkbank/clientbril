# 01 Het panel bouwen: intake en acht kaarten

## Intake: vier vragen, één per bericht

Lees eerst zelf de website (homepage, aanbod en prijzen, over mij, eventueel `/sitemap.xml`) en laat de praktijkhouder alleen bevestigen wat je daar vond.

1. **Wat doe je en voor wie?** In gewone woorden, niet de slogan van de site.
2. **Wat bied je aan en wat kost het?** Ook wat gratis is.
3. **Vijf letterlijke zinnen van cliënten.** Uit een intake, een mail, een review. Zonder namen of iets herkenbaars.
4. **Wie haakt af of komt nooit?** Waar gaat het mis: bij de prijs, het eerste gesprek, na één keer?

Bewaar de antwoorden in `intake`, zodat een volgend gesprek niets opnieuw vraagt.

**Plakt iemand iets herkenbaars**, zeg dat vriendelijk, herhaal het niet en gebruik alleen het anonieme deel.

### Nog geen cliënten of geen zinnen?

Verzin dan geen panel uit het niets, maar werk in deze volgorde:
- **Herkennen:** geef tien zinnen die cliënten in dit vak en dit land typisch zeggen (zie `03`). De praktijkhouder kiest welke ze herkent. Die tellen als `herkend`.
- **Openbare taal:** met de zoek- en leesfunctie van Claude, hooguit vier zoekopdrachten: reviews van collega's en een forum waar mensen deze hulpvraag stellen. Neem de toon mee, nooit namen, en herschrijf in eigen woorden. Die tellen als `markt`.
- **De rest is een aanname.** Benoem het. Zijn er geen eigen en geen marktzinnen, zet `"op_aannames": true`.

## De acht kaarten

**De kaart gaat over de persoon, nooit over je aanbod.** Zet geen productnamen, prijzen van jouw aanbod of reacties op een idee op de kaart. Die horen bij een vraag. Zo blijft het panel bruikbaar voor elke volgende vraag.

| Veld | Wat erin staat |
|---|---|
| `kop` | Hun probleem in hun eigen toon, mag een glimlach geven |
| `situatie` | Werk, woonplaats, wat er gebeurd is, in twee zinnen |
| `waarom_nu` | Wat hen deze week laat zoeken |
| `geprobeerd` | Wat ze al deden, ook gratis dingen en niets doen |
| `zegt` | Een of twee zinnen. De eerste rust op een echte cliëntzin, licht herschreven |
| `geld` | Hoe ze over geld denken, in hun woorden, zonder jouw prijzen |
| `haakt_af` | Waar ze in het algemeen op afhaken: jargon, lange teksten, een belofte |
| `vindt_je` | Waar ze hulp zoeken: huisarts, Instagram, een vriendin |
| `nachtelijk_googelen` | Wat ze om twee uur 's nachts googelen |
| `dimensies` | Vier getallen van 0 tot 100, zie hieronder |

**De mix van acht:** ongeveer vier kerncliënten, twee twijfelaars, één randgeval (iemand voor wie jij niet de goede plek bent: oefenen met nee zeggen en doorverwijzen) en eventueel één verwijzer of partner die meebeslist.

**Twee nee-stoelen.** Geef twee cliënten `"nee_stoel": true`. Zij verdedigen de sterkste reden om niet te kopen die bij deze praktijk past: de scepticus, wie iets anders wil dan jij biedt, wie al eens iets kocht en nooit gebruikte. Ze zijn geen karikatuur: ze hebben een echte reden.

**Vier dimensies,** zo verschillend mogelijk verdeeld:
- `geld`: 0 = elke euro telt, 100 = als het helpt maakt de prijs niet uit
- `fase`: 0 = net gebeurd, het moet nu stoppen, 100 = speelt al jaren
- `hulp`: 0 = nog nooit hulp gezocht, 100 = al veel geprobeerd
- `scepsis`: 0 = gelooft snel wat er beloofd wordt, 100 = wil bewijs

Past een schaal slecht bij deze praktijk, herformuleer hem dan bovenin het panel (`dimensies` met `links` en `rechts`).

## Controle voor je iets laat zien

1. **Elke kaart rust op een echte zin.** Elke echte zin hooguit twee keer gebruikt, telkens anders verwoord.
2. **Geen twee kaarten op dezelfde plek.** Het script waarschuwt bij te weinig verschil.
3. **Geen karikaturen.** Iedereen heeft een reden om ja en een reden om nee te zeggen.
4. **Geen gestapelde kwetsbaarheid.** Niet één persoon die arm, ziek, eenzaam en oud is. Leeftijd is geen zwakte.
5. **Zorg die klopt.** Het randgeval laat zien waar je grens ligt. Rode vlaggen gaan vandaag naar de huisarts, de werkgever alleen via de bedrijfsarts.
6. **Niets herkenbaars** uit de intake op een kaart.
7. **Wie mist er?** Laat de acht koppen zien als lijstje en vraag: wie komt er vaak bij jou die hier niet zit? Vervang hooguit één keer. Heeft het panel al vragen beantwoord, dan gaat de oude kaart naar `archief` en krijgt de nieuwe cliënt een nieuw nummer. Anders staan de oude antwoorden op naam van de nieuwe.

## Humor

Alleen in de `kop` en in `nachtelijk_googelen`. Lachen om de situatie, nooit om de persoon, de pijn, het lijf, de cultuur of het geld. Randgevallen en verwijzers zijn nooit de grap. Twijfel je, laat het weg.
