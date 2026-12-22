# De Cliëntbril

Een Claude-skill voor iedereen met een eigen praktijk (coach, therapeut, fysio, diëtist). Hij zet **acht verzonnen maar herkenbare cliënten** van jouw praktijk in een wachtkamer, gebouwd op wat jouw cliënten echt zeggen, en laat ze reageren op een prijs, een idee, een naam, je site of een mail. Licht en snel, om mee te sparren. Je bewaart het panel als tekstbestand in je Claude-project, zodat het in elk volgend gesprek klaarzit.

Het is een snelle eerste ronde, geen onderzoek. Elke vraag eindigt met een kleine test die je deze week bij echte mensen doet.

## Installeren

1. Download `clientbril.zip` bij de [nieuwste release](https://github.com/praktijkwerkbank/clientbril/releases/latest), onder Assets.
2. Ga in Claude naar Instellingen, Mogelijkheden (Settings, Capabilities) en zet code uitvoeren aan ("Code execution and file creation" of "Create and edit files"), zodat de skill de wachtkamer kan tekenen.
3. Open in de zijbalk Plugins, klik op Add en dan op Upload plugin, en kies de zip. Staat er in jouw zijbalk nog Customize? Dan upload je hem bij Customize, Skills.
4. Typ in een project voor je praktijk: "Bouw mijn cliëntenpanel".
5. Zet het tekstbestand dat je krijgt (`mijn-clientenpanel.md`) in de projectkennis. Vervang het na elke nieuwe vraag door de nieuwe versie.

## Wat je krijgt

- Acht cliënten die echt van elkaar verschillen, waarvan twee op een nee-stoel: zij verdedigen de sterkste reden om niet te kopen. De kaart gaat over de persoon, niet over je aanbod, dus het panel werkt voor elke volgende vraag.
- Een kort eerste gesprek van vier vragen. Nog geen cliënten? Dan herken je typische zinnen en leest Claude je site en openbare reviews.
- Drie werkvormen: een vraag aan het panel, een gesprek aan tafel en een kennismaking oefenen.
- Per vraag één pagina van hooguit één A4: drie zinnen, de zwaarste bezwaren, wie wat zegt, en een toetsblok (een weddenschap, een vraag aan drie echte cliënten, de kleinste test en een stopregel met datum).
- Geen nepprecisie: prijsgevoel in woorden, en een waarschuwing als het panel verdacht positief is.
- Een visuele wachtkamer (`clientenpanel.html`) met een inhoudsopgave van je vragen, en een tekstbestand voor je projectkennis.

## Privacy

Plak nooit namen of andere dingen waaraan een echte cliënt te herkennen is. De skill herinnert je eraan.

Gemaakt door Jens Kemna, Praktijkwerkbank (praktijkwerkbank.nl). Teksten CC BY 4.0, code MIT (zie LICENSE). Zoals hij is: zie BOUWPAKKET.md.
