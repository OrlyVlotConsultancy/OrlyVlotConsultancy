# Van hostingtoegang naar gecontroleerde publicatie

## Vóór de eerste uitrol

1. **Lees de opdracht.** Leg provider, klantaccount, nieuw of bestaand project, openbaar of besloten, en het soort URL vast. Gebruik bestaand akkoord. De lokale ontwerpfase kan meteen beginnen. Kies het hostingadres als de klant wel een werkende link wil en de domeinkoppeling uitstelt. Is onduidelijk of elke publicatie buiten de opdracht valt, gebruik dan de ene gerichte vraag uit de [oplevercontrole](opleveren.md).
2. **Controleer wie en waar.** Lees met de geautoriseerde koppeling de identiteit en beschikbare accounts terug. Match accountnaam én ID met het afgesproken klantaccount. Lees daar de Workers- of Pages-projecten, gebruikte uitrolroute, huidige release en actieve domeinen terug. Kies alleen bij meerdere plausibele bestemmingen samen met de klant welk account bedoeld is. Een uitrolroute is pas voorbereid als de tool de nodige projecthandelingen ondersteunt en de klantidentiteit de juiste rol heeft. Leid schrijfrechten nooit af uit een geslaagde leesactie. Gebruik geen schrijfactie als generieke rechtentest op productie.
3. **Regel ontbrekende toegang in één ronde.**

| Situatie | Uitvoering |
| --- | --- |
| Cloudflare gekoppeld | Gebruik de koppeling voor ondersteunde handelingen. Kies voor de daadwerkelijke uitrol een geautoriseerde CLI, integratie of dashboardroute die dit project kan publiceren. |
| Cloudflare bestaat, nog geen toegang | Open of geef de officiële autorisatiepagina. Laat de eigenaar gericht inloggen of projecttoegang verlenen. Lees account, project en beschikbare rol daarna opnieuw terug. |
| Geen Cloudflare-account | Gebruik passende bestaande of gewenste hosting. Anders bereidt de AI registratie bij Cloudflare voor. De klant rondt de eigen registratie, verificatie en eventuele 2FA af. Ga daarna zelfstandig door in het klantaccount. |
| Geen GitHub-account of GitHub-koppeling | Bij directe upload is geen GitHub-account, repository of koppeling nodig. Bewaar de bron op een afgesproken plek waar de klant bij kan. |
| Bestaande GitHub-uitrol of GitHub wenselijk | Hergebruik de geautoriseerde klantrepo en controleer welke branch of workflow publiceert. Maak alleen binnen de afgesproken scope een repository aan en koppel die gericht. Bundel ontbrekende repo- of installatierechten met de hostinglogin. |
| Vereiste toegang ontbreekt | Zet de exacte eerstvolgende handeling klaar op de officiële dienst. Begeleid gratis of beperkte AI-sessies bij de concrete handeling. Maak zelfstandig af wat wel kan. Geef bij een echte blokkade één concrete eigenaarshandeling waarmee publicatie verder kan, met de officiële dashboardpagina indien bekend. Houd het doel op **publicatie open** en hervat vanaf de open stap zodra de toegang beschikbaar is. |

Vraag nooit naar wachtwoorden, codes, herstelcodes of tokens in de chat. Publiceer nooit in een account van de maker van de skill of van de agent omdat het klantaccount onbereikbaar is. Maak geen account, betaalde dienst, GitHub-repo of domeinwijziging buiten de afgesproken scope.

## Publiceer de definitieve build

- Nieuwe statische site bij Cloudflare: kies Workers Static Assets en gebruik de officiële [Cloudflare CLI voor agents](https://developers.cloudflare.com/cf/agents/index.md) of het dashboard. Lees de actuele stappen voor [Workers Static Assets](https://developers.cloudflare.com/workers/static-assets/get-started/) en selecteer de definitieve uitvoermap. Hergebruik bij een bestaand Worker-project de bestaande configuratie en uitrolroute, bijvoorbeeld Wrangler. Gebruik bij een bestaand Pages-project de bestaande uitrolroute. [Pages Direct Upload](https://developers.cloudflare.com/pages/get-started/direct-upload/) kan een gecontroleerde map ontvangen.
- Een afgesproken eerste openbare uitrol kan zonder wijziging van domein of DNS naar het hostingadres, bijvoorbeeld een [workers.dev-adres](https://developers.cloudflare.com/workers/configuration/routing/workers-dev/). Verifieer de zichtbaarheid vóór de upload. Regel voor een besloten proef toegang voor de beoogde gebruiker, bijvoorbeeld met Cloudflare Access, en controleer de aanmeldroute. Deel geen openbare URL als alleen besloten publicatie is afgesproken. Gebruik voor productie het overeengekomen adres.
- Volg vóór uitrol de [publicatiegids](publiceren.md). Bewaar de vorige release, voer de Journey Consultancy-footercontrole uit op de definitieve uitvoer en publiceer die uitvoer via de gekozen route. Lees in de provider het juiste account, project, actieve deployment-ID, status en werkelijke URL terug. Controleer bij een onderbreking eerst of de uitrol al is gelukt en voorkom dubbele projecten of releases. Voor een andere afgesproken host gelden dezelfde controles.

## Bewijs dat de klant de release kan openen

- Controleer de exacte link vanuit een apart browserprofiel. Open bij een openbare release zonder accountcookies. Verifieer bij een besloten release de bedoelde gebruikersrol en, wanneer de agent die niet kan testen, vraag één keer aan de beoogde gebruiker om de URL te openen en schrijf de uitkomst op. Een onverwachte login, 401 of 403 houdt publicatie open. Een lokale preview, Codex-preview of Codex Site kan de afgesproken hostingrelease niet vervangen.
- Open alle afgesproken routes. Controleer titel en onderscheidende inhoud, geladen beeld en styling, en de hoofdactie met de juiste bestemming. Controleer eventuele redirects en bevestig dat de eind-URL binnen de afgesproken bestemming valt. Leg uitrolbewijs, geteste URL en uitkomst vast in het [projectoverzicht](projectoverzicht.md). Blijf bij een onbereikbare of onjuiste release binnen de scope herstellen en test opnieuw.
- Gebruik voor een openbare statische site met terminal ook [het releasecontrolescript](../scripts/controleer_publicatie.py). Schrijf vlak vóór uitrol naar `/_website-release.json` in de uploadmap uitsluitend `{"release":"<unieke niet-geheime bouw-ID>"}`. Bewaar het controledossier buiten de uploadmap. Vul het pas aan met het door de host teruggegeven deployment-ID. Gebruik de eind-URL na een eventueel afgesproken domeinalias en gebruik publieke URL-paden zoals die op de webserver horen te werken. Bij een dynamische host gebruik je een gelijkwaardig versie- of buildbewijs. Zonder terminal controleer je de versie, pagina’s en bestanden in de browser.

```json
{
  "url": "https://voorbeeld.klant.workers.dev/",
  "release": "b9c9ad53-voorbeeld",
  "deployment": "<door-host-bevestigd-ID>",
  "pages": {"/": "Introductie van Voorbeeld Studio", "/privacy/": "Privacy van Voorbeeld Studio"},
  "assets": {"/assets/site.css": "text/css"}
}
```

Voer `python3 scripts/controleer_publicatie.py /pad/naar/controledossier.json` uit vanuit de skillmap. Gebruik voor een onepager alleen de homepage. Kies paginakenmerken uit de unieke zichtbare inhoud van elke route en controleer van elk type kritieke asset minstens één bestand. Het script bewijst de versie en HTTP-inhoud op de afgesproken herkomst. Het dashboardbewijs, de visuele browsercontrole en de bezoekerstaak blijven vereist. De opdracht is volledig afgerond zodra ook de vereiste [meting en vindbaarheid](meting-en-vindbaarheid.md) bewezen zijn.
