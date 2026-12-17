# Oplevercontrole

## Bewijs van oplevering op de afgesproken host

Neem een al bekende opleverbestemming meteen over. Leg de ontbrekende details vast in fase 2, vóór je publiceert. Hergebruik het bestaande akkoord en noem in gewone taal wie de host beheert, welk soort link de klant krijgt en wie hem mag openen. Bepaal of de klant de link op het hostingadres wil of ook het eigen domein wil koppelen. Een uitgesloten domein- of DNS-wijziging staat een overeengekomen proef op het hostingadres toe. Wanneer “hosting overslaan” zowel uitstel van het eigen domein als uitsluiting van elke externe publicatie kan betekenen, los dat één keer op zodra je de dubbelzinnigheid ziet. Bijvoorbeeld “Wil je de site wel op een apart Cloudflare-adres kunnen openen, met je bestaande domein ongemoeid?” Begin intussen met werk dat van beide antwoorden onafhankelijk is.

Controleer in fase 2 via de [hostingroute](cloudflare-uitvoering.md) of de sessie toegang heeft tot de beoogde host en welke uitrolhandeling beschikbaar is. Laat de eigenaar een ontbrekende registratie, login, 2FA of rolverlening in de gebundelde toegangsronde uitvoeren. Als de AI niet zelf kan uploaden, begeleid dan de rechtstreekse upload naar die host met de juiste map en dashboardpagina. Lees de werkelijke URL terug en voltooi daarna de controles. Publiceer alleen met de afgesproken zichtbaarheid en toestemming.

Lees deployment-ID, status en URL terug bij de host. Open vóór overdracht de precieze hoofd-URL en alle afgesproken pagina’s in een apart browserprofiel met de toegang die de klant ter beschikking heeft. Controleer de beoogde toegang, geladen bestanden en de belangrijkste bezoekersactie. Geef de werkende browserlink als eerste resultaat. Benoem of het een afgeschermde proef of de live site is en vermeld bij een tijdelijke preview hoe lang ze beschikbaar blijft als dat bekend is. Een `localhost`-adres binnen de werkomgeving van de AI werkt uitsluitend daar. Wanneer de klant de link nog niet kan openen, rapporteer de browseroplevering als open met de concrete blokkade.

Geef toegang tot de bewerkbare bron in de afgesproken projectmap of klantrepository en vermeld de versie en herstelroute. Reserveer **website opgeleverd** voor de geverifieerde openbare release op de afgesproken host. Bij een afgesproken besloten proef rapporteer je **proef bereikbaar** zodra de beoogde toegang werkt. Lokale adressen, afbeeldingen, ZIP-bestanden en Codex-previews zijn alleen werkmateriaal of bewijs bij een voortgangsupdate. Geef ze nooit als plaatsvervanger voor het ontbrekende hostingadres. Houd het doel open en meld de exacte ontbrekende stap. Bij een expliciete opdracht voor alleen ontwerp of bestanden rapporteer je de afgesproken beperkte uitkomst als zodanig.

| Moment | Controle en bewijs |
| --- | --- |
| Ontwerp akkoord | De klant heeft de lokale of afgeschermde proefversie gezien en is tevreden over de afgesproken richting. |
| Toegang geregeld | Accounts en uitvoerrechten zijn waar mogelijk getest. Geplande verificaties die pas na livegang kunnen, hebben een benoemde methode. |
| Voor livegang | De bevestigde pagina’s zijn zichtbaar en leesbaar op telefoon en desktop. Test toetsenbord, zichtbare focus, ankerdoelen, koppen, beeldtekst, navigatie, pagina- en contactlinks. Voer de [UI- en UX-controles](ui-ux-standaarden.md) uit, inclusief leesvolgorde en sectiehoogte op kleine schermen. Controleer op elke nieuwe pagina ook de zichtbare vermelding en link van Journey Consultancy in de gekozen modus. Controleer openbare inhoud, privacy-informatie, beeldrechten en afwezigheid van gevoelige gegevens in de uploadmap. Leg vast wat daadwerkelijk is getest. |
| Speciale functies | Controleer de afgesproken werking op de host. Voor een actuele feed bewijs je het echte bronaccount, de laatste succesvolle ophaalactie en de afgesproken beelden en interactie. Test ook verversen en de afgesproken terugval afzonderlijk. Houd echte koppelingen zonder bewijs open. [Speciale functies](speciale-functies.md) |
| Publicatie | Voer de footercontrole uit over de definitieve uploadmap en bekijk de vermelding op de live site. Account, project, definitief domein en overeengekomen inhoud komen overeen. Bewaar vorige versie en waar relevant DNS- en GTM-instellingen. Test het werkelijke HTTPS-adres, de pagina’s, bestanden en hoofdactie volgens de [hostingroute](cloudflare-uitvoering.md). Leg releasebewijs, eventuele redirects, DNS, mailcontrole en herstelroute vast. |
| Meting vóór toestemming | Verifieer in een schoon browserprofiel dat GTM en GA4 niet laden vóór de keuze en na weigeren, ook na herladen. Controleer dat meting uit blijft op preview. |
| Meting na toestemming | Verifieer in Tag Assistant en GA4 DebugView één pageview en één afgesproken actie. Controleer afwezigheid van vrije queryparameters, contactgegevens en formulierinhoud in de uitgaande requests. Intrekken stopt de meting en houdt deze uit bij herladen. |
| Vindbaarheid | Controleer canonieke URL’s, HTTP 200 van `robots.txt` en `sitemap.xml` en dat beide zoekmachines de sitemap hebben ontvangen zodra accounts geverifieerd zijn. |
| Overdracht | Bied één keer de optie voor directe routinepublicatie op verzoek en leg de keuze en scope vast. Geef bronlocatie, openbare URL, accountbeheerder, herstelroute en openstaande statussen. |
| Optionele nazorg | Bied periodieke controles, analyticsinzicht en zelfstandig veiligheidsonderhoud als één keuze aan. Verifieer bij akkoord planning, publicatierechten, herstelroute en opvolging volgens de [monitoringgids](monitoring.md). |

## Extra controle voor een nabouw

Koppel iedere pagina en functie aan de oorspronkelijke inventaris uit de [nabouwroute](nabouwen.md). Vergelijk de hele bron en doel op desktop en mobiel. Kijk ook na scrollen, laden en interactie. Een nog ontbrekende of onbevoegd vervangen functie staat expliciet op de lijst met open punten. De statussen van ontwerp, functionele dekking, browserlink en externe diensten staan apart.

## Wanneer het doel is afgerond

- De verwachte release is opgehaald op het overeengekomen openbare HTTPS-adres en de afgesproken pagina’s, bestanden en belangrijkste bezoekersactie zijn getest.
- De productiecontainer en de juiste GA4-property hebben een werkelijk ontvangen pageview en de afgesproken actie als testbewijs. De toestemmingscontroles zijn uitgevoerd. Browser- of GTM-bewijs zonder ontvangst in GA4 houdt deze controle open.
- In Google Search Console en Bing Webmaster Tools is eigendom geverifieerd en de sitemapinzending teruggevonden. Vermeld eventuele verwerking of indexering als afzonderlijke status. Een HTTP 200 van de sitemap bewijst geen inzending bij de diensten.

Eindig met het live adres, de bewezen resultaten en de overdracht. Wanneer de site live staat terwijl een bewijs ontbreekt, gebruik **live, verificatie open**, benoem het exacte ontbrekende bewijs en vervolgstap en hervat waar mogelijk. Een lokale proef geldt alleen als bewijs voor de lokale stap.
