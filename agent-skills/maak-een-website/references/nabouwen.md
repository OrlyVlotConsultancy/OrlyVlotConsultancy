# Een bestaande website getrouw nabouwen

Kies deze route wanneer de klant vraagt een website na te bouwen, te reconstrueren of te verhuizen met behoud van de ervaring. Een website die de klant alleen als inspiratie noemt, hoort bij de [designrichtlijnen](design.md). Controleer welke rechten en bronnen de opdrachtgever heeft en werk binnen die opdracht.

## Inventariseer vóór je bouwt

1. **Bepaal bereik en uitzonderingen.** Gebruik de opgegeven bron en overeengekomen browserbestemming. Lees de gevraagde uitzonderingen letterlijk en registreer per pagina of onderdeel wat anders mag. Toestemming voor een link of embed bij één dienst geldt uitsluitend voor die dienst. Hosting, DNS, tracking en eventuele accountaanmaak hebben elk de afgesproken reikwijdte. Vraag alleen als een concrete, wezenlijke keuze nodig is.
2. **Vind alle afgesproken pagina’s.** Vergelijk sitemap, hoofd- en footernavigatie, inwendige links en door de klant gegeven routes. Neem openbare inhoudspagina’s op, ook wanneer ze op een van die plekken ontbreken. Registreer een bekende maar onbereikbare pagina als open. Neem externe bestemmingen op als functies van de verwijzende pagina; bouw ze alleen na wanneer dat onderdeel van de opdracht is.
3. **Leg per pagina de volledige bron vast.** Bekijk desktop en mobiel in de browser. Scroll tot voorbij de footer, wacht op lazy-loading en open relevante menu’s, tabs, accordions, carrousels en dialoogvensters. Neem inhoud, sectievolgorde, beelden, navigatie, formulieren, feeds, kaarten, reviews, embeds en hun relevante toestemmings- en fouttoestanden op. Leg ook onderdelen vast die alleen op één viewport zichtbaar zijn. Gebruik per viewport een volledige schermafbeelding die de hele route toont. Sla bronbewijs op naast de inventaris, buiten de publieke uploadmap. Als browserbewijs ontbreekt, registreer dat als open.
4. **Bewaar de broninventaris afzonderlijk.** Geef elke bronpagina en elk wezenlijk onderdeel een uniek, stabiel ID binnen zijn pagina. Werk een nieuw ontdekt brononderdeel bij in de inventaris én in de vergelijking. Verwijder geen brononderdelen uit de inventaris om een test te laten slagen.

## Onderzoek speciale functies en leg de route voor

Als je een feed, reviewwidget, afspraakmodule, calculator, ledenomgeving, formulier met externe verwerking of andere afhankelijke functie vindt, volg dan [speciale functies](speciale-functies.md). Onderzoek de huidige werking en de kosteloze alternatieven vóór je die functie bouwt of koppelt. Neem alle gevonden functies samen mee in één voorstel. Behoud afgesproken uitzonderingen per onderdeel en hergebruik bestaand akkoord wanneer de route daar al concreet onder valt. Werk tegelijk verder aan ontwerp en onderdelen die losstaan van de keuze.

## Bouw en vergelijk

- Behoud de overeengekomen inhoud, de volgorde van secties, huisstijl, bruikbaarheid op mobiel en de werking van interactieve onderdelen. Je mag de interne implementatie vereenvoudigen als de bezoeker dezelfde afgesproken ervaring houdt. Gebruik echte, toegestane beelden. Houd ongeautoriseerde productieacties, meetverkeer, reserveringen en formulieren buiten testhandelingen.
- Registreer per brononderdeel hoe het is nagebouwd en wat je hebt gecontroleerd. Een link in plaats van een feed, reviewwidget, kaart of formulier is een functionele wijziging. Een voorbeeld, vervanging of uitsluiting telt alleen mee als de klant die voor dit specifieke onderdeel heeft toegestaan. Noteer de akkoordreferentie. Bij ontbrekende toegang maak je onafhankelijk werk af en laat je de integratie open.
- Open de werkelijke preview. Vergelijk elke afgesproken pagina naast het origineel op overeenkomstige desktop- en mobiele breedte, van boven tot onder. Controleer sectievolgorde, zichtbare inhoud, beeld, navigatie, mobiele varianten en de functie van iedere uitzondering. Test interactieve elementen en echte linkbestemmingen. Bouw of verbeter totdat de afgesproken dekking en werking er is.
- Voer de [volledigheidscontrole](../scripts/controleer_nabouw.py) uit wanneer de omgeving Python en bestanden ondersteunt. In een beperkte sessie loop je dezelfde bron- en doelrijen handmatig na en leg je hetzelfde bewijs vast. De controle vergelijkt IDs, bewijsbestanden, statussen en toestemming. De agent beoordeelt het browserbewijs en de werkelijke werking zelf.
- Geef de gecontroleerde link op de afgesproken host en vermeld waar de klant de bewerkbare bron vindt. Meld **nabouw onvolledig** zodra een onderdeel of controle nog openstaat. Noem de pagina, functie en blokkade. Houd externe diensten apart bij volgens [meting en vindbaarheid](meting-en-vindbaarheid.md). Autorisatie voor het bestaande domein of dashboard volgt alleen uit de concrete opdracht.

## Formaat van de controle

Bewaar twee JSON-bestanden in het projectdossier. Screenshots en bewijs liggen bij de JSON of in een submap. Gebruik voor visueel bewijs PNG, JPEG of WebP en gebruik paden relatief aan het dossier. Maak het dossier niet openbaar met de websitebestanden.

- `bron.json` bevat `pages`. Elke pagina heeft `id`, `url`, `desktop`, `mobile` en een niet-lege lijst `parts`. De desktop- en mobiele velden verwijzen naar het volledige visuele bronbewijs. Een onderdeel heeft `id` en `label`.
- `vergelijking.json` bevat ook `pages`. Gebruik exact dezelfde pagina-IDs. Een behouden pagina heeft `mode: "behouden"`, `url` van de proefversie, `desktop` en `mobile` voor het doelbewijs, en `parts` met dezelfde onderdeel-IDs. Elk onderdeel krijgt `mode`, `status` en `proof` met een concrete browserobservatie. Gebruik `mode: "behouden"` voor dezelfde publieke werking, ook bij een andere interne techniek. Gebruik `"link"`, `"embed"`, `"vervangen"` of `"weggelaten"` voor afgesproken afwijkingen. Elke afwijking vereist `approval`. Een bewuste uitgesloten pagina heeft `mode: "weggelaten"`, een eigen `approval`, `status` en `proof`; de onderdelen van die pagina vallen dan onder die afspraak.
- Zet `status: "geverifieerd"` alleen na de werkelijke controle. Gebruik anders `"open"` en verklaar waarom in `proof`. De vergelijking telt dan niet als volledig.

```sh
python3 scripts/controleer_nabouw.py project/bron.json project/vergelijking.json
```
