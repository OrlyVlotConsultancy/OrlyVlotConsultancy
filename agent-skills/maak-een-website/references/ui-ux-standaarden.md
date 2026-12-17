# UI- en UX-standaarden voor websites

Gebruik deze standaarden vanaf het eerste ontwerp en controleer ze op de gehoste versie. Kies bij een uitdrukkelijke wens of een goedgekeurde huisstijl de afgesproken variant. Leg een relevante afwijking en het effect voor bezoekers in één zin vast. Toegankelijkheid, privacy, beveiliging en de werking van de belangrijkste bezoekerstaak blijven toetsbaar.

## Eerste scherm en ritme

- Geef elke sectie één duidelijke functie. Bepaal eerst wat de bezoeker moet begrijpen of doen. Stem daarna kop, tekst, beeld, uitlijning en ruimte op die taak af. Toon in het eerste scherm de identiteit, het aanbod en de voor deze pagina belangrijkste actie. Gebruik de hele pagina om het verhaal verder uit te werken.
- Gebruik een schermvullende introductie wanneer beeld, inhoud en hoofddoel dat dragen. Reken de hoogte van een blijvende menubalk mee. Gebruik een minimale hoogte, bijvoorbeeld de kleine viewporthoogte met ruimte voor de header. Laat tekst en acties meegroeien bij langere inhoud, zoomen of een liggend scherm. Houd gewoon scrollen als standaard.
- Beoordeel de inhoud van een schermvullend blok, inclusief fotografische uitsnede, tekstbreedte, koptekst, CTA en gebruikte witruimte. Staat er nog weinig inhoud, zet die sterker in verhouding tot het beeld of maak het blok korter. Een korte socialbalk, formulierstap, contactblok, filter of status hoeft geen heel scherm te vullen. Koppel een korte strook aan het inhoudsblok waarbij ze hoort. Een feed of kaartenlijst mag over meerdere schermen lopen. [MDN viewport-eenheden](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/length) · [GOV.UK Layout](https://design-system.service.gov.uk/styles/layout/)

## Breedte, uitlijning en fotografie

- Trek geschikte sectieachtergronden door tot de schermranden. Plaats de inhoud in een gecentreerde container met een maximale breedte en vaste, responsieve zijmarges. Gebruik dezelfde uitlijnlijnen voor terugkerende secties, ook als de achtergrondkleur verandert.
- Gebruik als startpunt circa 1.200 px voor menubalk en footer, circa 960–1.040 px voor algemene inhoud, kaarten en kolommen, en circa 680–760 px voor rustige tekstblokken. Op een desktop van 1.440 px is dat ongeveer 83%, 67–72% en 47–53%. Laat inhoud op mobiel doorlopen tot aan comfortabele zijmarges van meestal 16–24 px. Laat brede kaarten of tabellen gericht uitwijken als hun functie dat vraagt. Controleer de werkelijke regellengte met het gekozen lettertype. De maten zijn ontwerpuitgangspunten voor dit type site. [GOV.UK Layout](https://design-system.service.gov.uk/styles/layout/) · [USWDS Typography](https://designsystem.digital.gov/components/typography/)
- Controleer de hero op desktop en mobiel op de oorspronkelijke helderheid, uitsnede en zichtbaarheid van het onderwerp. Pas zo nodig het beeldkader per schermbreedte aan. Plaats eventuele schaduw of overlay gericht achter de tekst, en controleer ook de lichtste delen onder de tekst op contrast. Bij een onrustige uitsnede kan een afzonderlijk tekstvlak de foto beter tot zijn recht laten komen. [WCAG Contrast Minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

## Navigatie en acties

- Gebruik op scrollbare pagina’s standaard een compacte sticky menubalk wanneer bezoekers dezelfde hoofdacties of navigatie verderop nog nodig hebben. Kies de eenvoudigere gewone header voor een korte taak of wanneer de beschikbare schermhoogte en de inhoud dat vragen. Zorg dat ankerdoelen, toetsenbordfocus, formulierfouten en links direct onder de header zichtbaar blijven. Test ook bij inzoomen, liggende schermen en een geopend menu. Gebruik bijvoorbeeld scrollpadding ter hoogte van de echte header.
- Geef de hoofdknop een tekst die de actie benoemt. Houd koppen, menulabels, knoppen en links voorspelbaar. Gebruik een echte link voor navigatie en een knop voor een lokale actie. Toon het mobiele menu met een herkenbare naam. Laat het sluiten via toetsenbord en geef focus terug aan de opener wanneer het een overlay is. Bied een manier om herhaalde navigatie over te slaan. [USWDS Header](https://designsystem.digital.gov/components/header/) · [WCAG Focus Not Obscured](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) · [MDN position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position)

## Leesbaarheid en toegankelijke bediening

- Houd lopende tekst op desktop gewoonlijk rond 45–75 tekens per regel. Rond 66 is een bruikbaar richtpunt voor langere tekst. Laat de regelbreedte op een klein scherm vanzelf afnemen. Gebruik een samenhangende schaal voor tekst, koppen en afstanden. Kies tussenruimte die bij elkaar horende inhoud herkenbaar maakt. Controleer het resultaat met de echte lettertypen en de langste teksten. [USWDS Typography](https://designsystem.digital.gov/components/typography/) · [GOV.UK Layout](https://design-system.service.gov.uk/styles/layout/)
- Gebruik WCAG 2.2 AA als basis. Controleer onder meer normale tekst op minimaal 4,5:1 contrast, grote tekst op 3:1, focus en bediening via toetsenbord, labels, betekenisvolle links en een logische koppenvolgorde. Test reflow bij 320 CSS-pixels, tekstvergroting en door de bezoeker aangepaste tekstafstand. Controleer contrast ook over de lichtste delen van een foto achter tekst.
- Mik voor losse knoppen en menu-iconen op 44 × 44 CSS-pixels als comfortabele standaard. WCAG 2.2 AA noemt 24 × 24 CSS-pixels als minimum voor aanwijsdoelen, met uitzonderingen onder andere voor voldoende afstand en links in tekst. Geef pictogramknoppen een toegankelijke naam. Geef informatieve media een zinvol tekstalternatief en decoratieve media een leeg alternatief. [WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) · [Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)

## Formulieren, feedback en snelheid

- Vraag alleen noodzakelijke gegevens. Gebruik zichtbare labels, passende invoertypes, autocomplete voor herkende gegevens en aanwijzingen vóór de invoer. Toon een concrete fout bij het veld, bewaar de geldige invoer en maak bij meerdere fouten een overzicht met links naar de velden. Toon bij wachten en na verzending een duidelijke status. Test een succes, een fout en herstel. [GOV.UK Error Summary](https://design-system.service.gov.uk/components/error-summary/)
- Kies beelden voor de werkelijke schermbreedte en reserveer hun ruimte vooraf. Prioriteer het hoofdbeeld en laad materiaal onder de vouw later. Vermijd scripts die geen functie hebben en reserveer ruimte voor kaarten en widgets. Gebruik voor Core Web Vitals de richtwaarden LCP ≤ 2,5 s, INP ≤ 200 ms en CLS ≤ 0,1. Deze grenswaarden gelden voor het 75e percentiel van echte bezoeken op mobiel en desktop afzonderlijk. Een labtest is een aanwijzing voor verbeteringen. [Core Web Vitals](https://web.dev/articles/vitals)

## Controle vóór overdracht

- Loop de belangrijkste bezoekerstaak af op de gehoste versie. Test bij minimaal 320 en 390 CSS-pixels, een desktopbreedte en een lage liggende viewport. Controleer eerste scherm, sectieovergangen, contrast, toetsenbordfocus, ankerlinks, mobiele navigatie en horizontale overloop.
- Test met echte inhoud en waar relevant langere tekst, laadstatus, fouten, een lege toestand en uitvallende externe widgets. Controleer van welke onderdelen de werking of meting daadwerkelijk is bewezen. Vul de resultaten in bij het [projectoverzicht](projectoverzicht.md).

## Onderzoeksbasis

De onderzoeksvraag was welke keuzes een scannende bezoeker helpen zonder de pagina onleesbaar te maken op kleine of lage schermen. Vergeleken zijn een vaste schermhoogte, een groeibare schermvullende sectie en inhoudsgestuurde secties. Ook zijn een gewone en een blijvende header vergeleken. De criteria waren zichtbaarheid van de hoofdactie, leesbaarheid, toegang tot navigatie, toetsbaarheid en gedrag bij vergroting.

| Bronsoort | Bevinding | Grens aan de conclusie |
| --- | --- | --- |
| W3C WCAG 2.2 en toelichtingen | Reflow, zichtbare focus en voldoende bedieningsruimte zijn concrete toetscriteria. | De richtlijn schrijft geen vaste blokhoogte of verplicht sticky menu voor. [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/) |
| MDN | De kleine viewport is stabiel bij uitklappende browserbediening. Sticky positionering hangt af van de scrollende context. | Dit beschrijft browsergedrag. De juiste sectiehoogte hangt af van de inhoud. [MDN Viewport Units](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/length) · [MDN Position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position) |
| USWDS en GOV.UK | Beperk lange tekstregels, richt navigatie in op wat bezoekers zoeken en maak invoerfouten herstelbaar. | Dit zijn praktijkrichtlijnen uit publieke design systems. Exacte maten zijn richtpunten voor het eigen merk en de bezoekerstaak. [USWDS Typography](https://designsystem.digital.gov/components/typography/) · [USWDS Header](https://designsystem.digital.gov/components/header/) · [GOV.UK Layout](https://design-system.service.gov.uk/styles/layout/) · [GOV.UK Error Summary](https://design-system.service.gov.uk/components/error-summary/) |
| web.dev | Laadtijd, interactiesnelheid en verschuivingen vragen andere metingen. | Zonder voldoende echte bezoeken blijft een gebruikersprestatieclaim open. [Core Web Vitals](https://web.dev/articles/vitals) |

De standaarden zijn gebaseerd op toegankelijkheid, browsergedrag en openbare design systems. Per website blijven bezoekersgedrag, merkvoorkeur en de optimale sectiehoogte afhankelijk van doelgroep en inhoud. Die keuzes vragen toetsing met echt gebruik zodra daarvoor gegevens beschikbaar zijn.
