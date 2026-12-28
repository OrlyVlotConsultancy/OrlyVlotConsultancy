# Eerst vaststellen wat de cijfers kunnen zeggen

Gebruik bij de keuze van insteken, vóór budgetverdeling, bij controle op livegang en bij evaluatie. Toets iedere belangrijke wijziging aan het doel uit de [campagnebrief](werkblad.md).

## Vóór productie

1. Formuleer de zakelijke vraag. Kies voor verkoop betaalde orders en bijdrage, bij leads een passende aanvraag en latere gewonnen klant, bij activering een relevante eerste taak. Leg tijd, populatie, databron en noemer vast. Kies een grens voor mogelijke schade zoals extra terugbetalingen, kosten of afmeldingen.
2. Vergelijk beschikbare tijd, budget en volume met de hoeveelheid informatie die je nodig hebt. Schat bij vergelijkbare historische gegevens een laag, basis- en hoog scenario. Budget gedeeld door CPA geeft de orde van grootte aan orders. Een doel-CPA is uitsluitend een rekenscenario. Voor andere doelen gebruik je een passende kostprijs per uitkomst.
3. Scheid een verkennende selectie, een gecontroleerde vergelijking en optimaliseren voor directe verkoop. Bij verkenning mag je verschillende concepten beoordelen op relevantie en begrip. Bij verkoop kan het platform de uitgaven ongelijk verdelen. Gebruik dat resultaat als observatie. Voor een oorzakelijke claim moet de opzet het verschil isoleren.
4. Houd per creatieve variant bron, insteek, testfactor, benodigde formaten, productiecapaciteit, doel, kosten en status bij. Kies een beperkte eerste selectie wanneer het volume te klein is. Bewaar overige ontwerpen als reserve met inzetvoorwaarde. Verminder de afgesproken oplevering nooit zonder overeenstemming.
5. Bij weinig verkeer onderzoek je eerst concrete fouten, klantreacties en begrip met een voorbeeld. Je kunt ook minder varianten vergelijken, langer meten of een grotere inhoudelijke verandering toetsen. Beschrijf de gevolgen van iedere keuze. Een kwalitatieve controle levert geen bewezen verkoopstijging.

## Experiment en meetkwaliteit

Bij een echte A/B-test definieer je vooraf één verschil, toewijzingseenheid, variantverhouding, hoofdmaat, basispercentage, kleinste commercieel relevant verschil, steekproef, onzekerheid, looptijd, correctie bij meerdere vergelijkingen en stopregel. Gebruik de [rekenhulp](../scripts/testopzet.py) alleen voor de beschreven situaties. Herbereken bij andere aannames.

- Voorbeeld voor een campagne van drie dagen met €50 per dag, een order van €80 en een doel-ROAS van 4. De doel-CPA is €20. Het budget vertegenwoordigt bij die aanname 7,5 aankopen. Zes beelden zouden bij gelijke verdeling gemiddeld 1,25 aankoop krijgen. Dat is geen onderbouwing om een klein verkoopverschil toe te schrijven aan het ontwerp.
- Voor een geplande, gelijk verdeelde proef met een binaire uitkomst geeft de opdracht `python scripts/testopzet.py proef 2 3 200` een indicatie bij 2% nu, 3% gewenst en 200 geschikte unieke deelnemers per dag in totaal. De invoer is in procenten. Gebruik deze benadering alleen bij onafhankelijke eenheden, één vergelijking, vaste eindmeting en toereikende verwachte aantallen. De geplande looptijd is exclusief conversievertraging en vereiste volledige bedrijfscycli. Kies voor meer armen, herhaalde metingen, clustering, zeldzame uitkomsten of omzet per bezoeker een passende andere analyse.
- Controleer bij uitlezen of registratie en toewijzing overeenkomen. Voor een 50/50-proef geeft `python scripts/testopzet.py verdeling 640 360` een aanwijzing voor een scheve verdeling. Onderzoek bij signalen duplicaten, uitval, toewijzing en selectief ontbrekende data vóór je uitkomsten beoordeelt. Een afwijking is geen automatisch bewijs van de oorzaak. Pas dit nooit toe op gewone algoritmisch verdeelde advertenties.
- Analyseer alle correct toegewezen eenheden volgens de vooraf gekozen opzet. Kies achteraf niet uitsluitend de mensen die een knop hebben gebruikt. Vergelijk even lange observatievensters. Rapporteer aantallen, absolute en relatieve verandering, onzekerheidsinterval en zakelijke betekenis. Als de data zowel een relevante daling als stijging toelaten, blijft de vraag open. Verleng een vaste proef niet telkens tot er een gewenste uitkomst is.

Bij één correct uitgevoerde, vooraf vastgelegde 50/50-proef met een binaire uitkomst geeft `python scripts/testopzet.py effect 40 1000 60 1000` het conversieverschil B min A met een 95%-interval in procentpunten. De argumenten zijn kopers A, toegewezen deelnemers A, kopers B en toegewezen deelnemers B. Gebruik unieke kopers. De berekening volgt de [Newcombe-methode met Wilson-intervallen](https://www.statsmodels.org/stable/_modules/statsmodels/stats/proportion.html). Beoordeel of het interval zowel een ongunstige als een zakelijk relevante uitkomst toelaat. Geen automatische winnaar. Controleer voor een leerbesluit ook de vergelijkbaarheid, mogelijke meetfouten, relevante neveneffecten en de geplande omvang. Gebruik deze methode niet bij tussentijdse selectie of algoritmische verdeling.

## Controle van de route

Maak per event een regel met gebeurtenis, definitie, positie, unieke sleutel, geldige waarde, verwachte bron, controlemoment en wat ermee wordt besloten. Controleer herladen, afgebroken betaling, extra product, dubbel binnenkomende events en kanaalwissel. Scheid orders, verkeer en platformattributie. Dezelfde order kan in verschillende rapportages staan. Tel die één keer op de gekozen zakelijke basis. Zet een ontbrekende waarde niet op nul.

## Dagelijkse diagnose

Werk van vroeg naar laat in de keten. Kies eerst de fout die de interpretatie van alle latere cijfers beïnvloedt. Leg de sterkste andere verklaring ernaast.

| Waarneming | Onderzoek eerst | Besluit of kleinste ingreep |
|---|---|---|
| Actief, nauwelijks uitgaven | Concept, review, datum, betaalstatus, doelgroep, bieding | Verhelp de bewezen leveringsblokkade binnen de opdracht. Verlaag een doel niet op gevoel. |
| Klikken, weinig landingen | Omleiding, apparaat, laadtijd, toestemming en meetverlies | Reproduceer de klik. Onderscheid een gebroken route van gebrekkige waarneming. |
| Veel bezoek, weinig kassastarts | Verschil tussen bronbelofte en hero, bewijs, prijs en doelgroepmix | Herstel het eerste inhoudelijke verschil. Controleer ook een ander segment. |
| Veel kassastarts, weinig orders | Onverwachte kosten, validatiefout, provider en orderregistratie | Controleer de betaalroute vóór een nieuwe paginaversie. |
| Stijgende frequentie, dalend resultaat | Uniek bereik, doelgroepmix, veilingkosten, uitgaande CTR, conversie na klik en CPA | Als vooral de respons verslechtert, vergelijk het bestaande concept met één nieuwe insteek. Bij gestegen veilingprijs of slechtere kassa eerst die oorzaak onderzoeken. |
| Goedkope leads, weinig klanten | Geschiktheid, opvolgtijd, aanwezigheid, offerte, uitval en vertraagde verkoop | Verbeter de eerste zwakke overdracht. Vergelijk kosten per passende aanvraag en klant. |
| Veel orders, weinig eerste gebruik | Levering, toegang, eerste taak, meetdekking | Herstel toegang of help bij de concrete taak. |
| Mailklikken zonder vervolg | Scanners, echte sessies, segment, bestemming en conversievenster | Gebruik sterkere signalen. Start geen persoonlijke opvolging op een onzekere klik. |

Rapporteer besluit, observatie met aantallen, onzekerheid, voorgestelde wijziging, alternatief, verantwoordelijke, toestemming, controlemoment en herstelstap. Bij een dagelijkse vraag volstaan de beslissing en één reden, met de onderbouwing in het dossier.

Bij adviesaanvragen volgt per stap een aparte telling van doorgestroomd, nog open, onbereikbaar, afgewezen en verloren met reden. Tel elk dossier één keer per meetmoment. Houd onbekend apart. Noteer eigenaar, uiterste opvolgdatum en het tijdstip waarop de uitkomst bekend werd. Registreer een gewonnen opdracht, factuur en betaling met eigen bron en datum. Behandel open aanvragen nooit automatisch als verlies of opdrachtwaarde als ontvangen omzet.

## Evaluatie en klantbehoud

Kies het eerste aantoonbaar waardevolle gebruik per product. Een verstuurde toegangscode is levering. Een daadwerkelijk afgeronde eerste taak kan activatie zijn. Controleer of dat signaal toegestaan en beschikbaar is. Bij onbekend gebruik blijft de hulp neutraal. Meet waar passend tijd tot eerste waarde, herhaald gebruik en behoud per cohort op dezelfde leeftijd. Bied uitleg waar iemand blijft steken, respecteer afmelding en bied geen tweede toegang aan wie het product al bezit.

Bij een abonnement behandel je een mislukte incasso als een afzonderlijk serviceprobleem. Vraag bij vrijwillig vertrek alleen waar passend naar de reden en laat de opzeggingsroute toegankelijk. Overweeg heractivering alleen bij een passende aanleiding, geschiktheid en toestemming. Controleer bij een adviestraject ook of de opdracht tot stand kwam, waarom andere aanvragen uitvielen en welke eerdere boodschap daarmee verband kan houden.

Houd drie soorten kennis apart.

- **Merkregel.** Een expliciete correctie geldt direct binnen de afgesproken reikwijdte. Bewaar een goedgekeurd voorbeeld en waarom het past.
- **Campagnebesluit.** Bewaar de gekozen optie, het afgewezen alternatief, bron, versie en heroverwegingsmoment. Neem een tijdelijke keuze niet stilzwijgend over voor een ander merk.
- **Prestatiebevinding.** Een enkel resultaat, een voorkeur of een onzuivere vergelijking blijft een hypothese. Een geldige gecontroleerde test met beslisrelevant resultaat of minstens twee onafhankelijke vergelijkbare praktijkmetingen met voldoende aantallen en controle van alternatieve verklaringen kan een begrensde les dragen. Noteer onzekerheid, dekking, tegenbewijs en vervaldatum. Toets bij hergebruik of de context nog klopt.

Sluit de cyclus door één concrete wijziging aan de brief of het volgende experiment voor te stellen. Geef de reden om de huidige aanpak te houden als de informatie nog geen verandering rechtvaardigt. Volg voor opslag en opvolging de aanwijzingen voor deze versie van de skill.
