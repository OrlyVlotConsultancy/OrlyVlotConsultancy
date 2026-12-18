# E-mail bedienen, meten en verbeteren

## Als de ondernemer vraagt hoe het gaat

Haal bij een rapportvraag zelfstandig het merk, de bedoelde periode, campagne- of reeks-ID en de laatste definitie op. Gebruik de bevoegde koppeling met verzenddienst, CRM, webanalyse en kassa, anders een besloten export. Verwerk alle pagina's onder hetzelfde peilmoment. Ontbreekt een bron, lever het aantoonbare deel en vermeld het ontbrekende effect. Vraag de ondernemer in gewone taal alleen naar het noodzakelijke ontbrekende gegeven. Geef als interface direct antwoord op vragen als ‘Hoe doet mail 2 het?’, ‘Welke variant verkoopt meer?’ en ‘Wat zou je aanpassen?’. Maak naast het rapport een concreet wijzigingsvoorstel. Leg een nieuwe variant of pauze alleen binnen opdracht vast en controleer de werkelijke status.

1. Neem merknaam, primaire en contrasterende accentkleur uit bestaande stijlen, brandguide of website. Bewaar één profiel per merk. Controleer leesbaarheid en onderscheid A/B ook met tekst. Gebruik bij ontbrekende huisstijl een herkenbaar neutraal ontwerp. Deel geen individuele contacten, persoonlijke onderwerpen, gevoelige segmenten of geheime links in het rapport. Beperk kleine herleidbare groepen.
2. Zet de cijfers zelf om naar het [invoerformaat](../assets/voorbeeld.json). Maak per campagne of reeks een rapport, per afzonderlijke mail een stap en per stap één groep of de twee vaste varianten. Gebruik bij echte data demo=false. Vervang álle voorbeeldgegevens. Gebruik null voor onbekende meetwaarden, nooit een verzonnen nul. Benoem de echte bron, periode, peildatum, versies, looptijd en beperkingen. Vermeng geen echte en fictieve rijen.
3. Genereer lokaal vanuit de skillmap met `python -B scripts/dashboard.py invoer.json rapport.html`. Dit maakt een zelfstandige interactieve momentopname met lokale bediening en afdrukweergave. Bij een gewone chat zonder uitvoerfunctie lever je dezelfde cijfers als tabel en een korte analyse. Noem dit geen live dashboard. Bij een verzoek om actualiseren lees je de bronnen opnieuw en bouw je de weergave opnieuw. Richt alleen bij opdracht een periodieke verversing in met gecontroleerde toegang, foutmelding en zichtbaar laatste succesvolle peilmoment.
4. Controleer totalen tegen de bron en test selectors, meetwaarden, verschil in procentpunten, ontbrekende waarden en mobiele weergave. Geef bovenaan het belangrijkste feit, wat dat waarschijnlijk betekent en één concreet advies. Deel het besloten bestand of een afgeschermde weergave. Het rapport bevat bedrijfsgegevens, plaats het niet in de publieke websitebuild.

### Velden en telregels

- summary is optioneel qua inhoud. Gebruik null als een betrouwbaar totaal ontbreekt. Bereken voor de hele reeks unieke deelnemers, unieke kopers en omzet op ontdubbelde betaalde orders binnen één vooraf gekozen venster per starter. Leg retouren, valuta en toerekening vast. Tel nooit stapcijfers op voor dit totaal. Dit sjabloon gebruikt euro. Pas bij andere valuta ook de formatter aan.
- Per stap en versie één bericht per unieke ontvanger na ontdubbeling van retries. Groepen sluiten elkaar uit. sent is werkelijk verstuurd, delivered is serveracceptatie. opens en clicks tellen unieke ontvangers met een signaal binnen de respectieve meetbare afgeleverde groepen open_n en click_n. CTR gebruikt click_n, geen opens. Vermeld selectieve dekking en scannerfilter. Als dezelfde persoon beide versies kreeg, onderzoek de vervuiling voor je vergelijkt.
- visits telt aantoonbare betrokken sessies op de bestemmingspagina volgens het gekozen attributiemodel. buyers telt unieke betalende kopers binnen buyer_n, de groep met een controleerbaar koopresultaat. Gebruik voor de primaire verkooptest waar mogelijk alle willekeurig toegewezen deelnemers met een volledig meetvenster, ook wie niet klikte. revenue is geverifieerde omzet, unsubs unieke afmelders. Rapporteer ook klachten, bounces en reacties wanneer beschikbaar. Een betaalde order is de verkoopbron, een klik is geen verkoopbewijs.
- goal is opens, clicks of buyers. minimum is het geplande aantal meetbare deelnemers per groep of null. Geef test, variantnaam en advies in gewone taal. De grafiek toont alleen een geobserveerd verschil. Baseer het advies op de hieronder beschreven analyse. Bereken bij de salespage ook de verhouding tussen toegeschreven aankopen en meetbare sessies als definitie, venster en koppeling aansluiten. Onderscheid uitval tussen klik en bezoek, tussen bezoek en checkout en tussen checkout en betaling.

## UTM standaard zelf uitvoeren

Voeg bij het opstellen, bouwen en wijzigen van campagnes, marketing in automations en nieuwsbrieven automatisch uniforme campagnecodes toe aan relevante openbare marketingbestemmingen in HTML en tekst. Gebruik dezelfde code in het rapport. Laat de ondernemer de parameters niet verzinnen. Sluit functionele service, afmelden, voorkeuren, inloggen, bevestiging, betaling, privéresultaten, persoonlijke of ondertekende links, mailto, telefoon en ankers binnen de mail uit. Een openbare verkooppagina kan wel. Pas geen persoonsgebonden meting toe zonder afzonderlijke beoordeling volgens [meten](bezorging.md). Gebruik alleen neutrale groepscodes, geen contact-, order-, testuitslag- of gezondheidsgegevens in de URL.

Hergebruik bestaande consistente naamgeving en de ingebouwde tagging van de provider waar die voldoet. Anders gebruik je kleine letters, cijfers en koppeltekens met vaste betekenis.

| Veld | Standaard | Voorbeeld |
| --- | --- | --- |
| utm_source | Herkenbare vaste herkomst van de mail | studio-mokka |
| utm_medium | email | email |
| utm_campaign | Eén stabiele code voor de editie of automationversie | thuisbarista-v1 |
| utm_content | Stap, variant en linkpositie | mail-03_b_knop-workshop |

Gebruik bij één groep basis. Houd bron, medium en campagne gelijk voor A en B. Registreer per link de bestemming, campagne, stap, variant en positie. Pas de parameterwaarden aan vóór providertracking, HTML-escape pas daarna. Controleer in de uiteindelijke proefmail beide varianten, tekstversie, bestaande queryvelden, fragmenten en redirects tot de juiste pagina. Bij strijdige tags eerst achterhalen welke laag ze toevoegt en één bron kiezen. Tag geen interne websitenavigatie opnieuw. Controleer samen met de websitebouwer toegestane campagneherkenning in analytics, eventuele domeinovergang en de koppeling met geverifieerde aankopen. Een ontbrekend analytics-signaal blijft onbekend. Zie [Google over campagnelinks](https://support.google.com/analytics/answer/10917952?hl=nl).

[marketing.py](../scripts/marketing.py) bevat functies voor een eigen adapter. Gebruik een expliciete lijst van gecontroleerde openbare bestemmingen. Roep tag alleen aan voor zulke marketinglinks. Een controle op woorden in de URL alleen is onvoldoende. Voorbeeld vanuit scripts:

```python
from marketing import tag
bestemming = "https://winkel.example/workshop"
url = tag(bestemming + "?taal=nl#boeken", landing=bestemming,
          source="studio-mokka", campaign="thuisbarista-v1",
          step="mail-03", variant="b", link="knop-workshop")
```

## De 200-grens en testvolgorde

Beoordeel bij de eerste inrichting, ieder campagnevoorstel en iedere rapportage hoeveel unieke, bereikbare en toegestane personen na uitsluitingen overblijven. Vanaf 200 per campagne of vergelijkbare instroomgroep van een automation stel je actief een specifieke splitstest voor. Beoordeel bij doorlopende instroom de unieke deelnemers per stap over een afgesproken periode en de verwachte instroom tot de einddatum. Gebruik als praktische start de laatste 30 dagen en de laatste vergelijkbare edities. Wie regelmatig 200 of meer bereikt krijgt een vaste testagenda en bij iedere evaluatie een volgende hypothese. Tel de mails van één persoon in een reeks nooit als afzonderlijke personen. Onder 200 eerst kwalitatief verbeteren of langer meten. Bij onvoldoende bewijs nooit een winnaar aanwijzen om de test af te ronden.

1. **Openpercentage.** Test eerst één onderwerpregel tegen een alternatief met een concretere belofte. Houd afzender, preheader, doelgroep, tijd, inhoud, CTA en landingspagina gelijk. Beoordeel verzendproblemen eerst. Automatisch laden of blokkeren van afbeeldingen kan opens vertekenen. Zonder betrouwbare, toegestane opens benoem je de beperking en kies je een meetbaar vervolgdoel.
2. **Doorklikratio.** Zet de gekozen onderwerpregel vast. Test één verschil in aanbodtekst, plaatsing of knoptekst. Gebruik unieke doorklikkers per meetbaar afgeleverd bericht. Controleer kliks op de primaire link en het daadwerkelijke bezoek, ook voor de variant met meer opens.
3. **Verkoop.** Controleer de belofte van de reeks, aanbod, salespage, checkout en betaling als één klantreis. Kies één wijziging in één laag. Bij een paginatest blijft de mail gelijk en regelt de websitekant de vaste paginavariant. Meet per toegewezen deelnemer de koopkans en aanvullend omzet, refunds en uitval. Vergelijk bij een reeks ook het totale resultaat vanaf de oorspronkelijke instroom. Latere stappen kunnen door eerdere aankopen een andere samenstelling hebben.

### Een test inrichten en beoordelen

Leg vóór de eerste verzending vast welke vraag, één primaire maat, basisniveau, kleinste relevante verbetering, doelgroep, variantinhoud, tijdzone, meetvenster, einddatum, benodigde steekproef en stopcriteria gelden. Houd klachten, afmeldingen, bezorging en uiteindelijke verkoop als randvoorwaarden bij. Kies bij lage volumes een gelijktijdige 50/50-verdeling over de hele groep. Stuur geen extra mail om een test te vullen.

Gebruik de ingebouwde willekeurige verdeling als die de toewijzing bewaart. Anders gebruikt de adapter group uit marketing.py met een geheime vaste serversleutel, experimentcode en intern contact-ID. De kans is 50/50, de werkelijke aantallen kunnen verschillen. Sla de eerste toewijzing onveranderlijk op met een unieke sleutel op experiment en deelnemer. Hergebruik die bij iedere stap, hervatting en retry binnen dezelfde test. Geen persoonsgegevens in tags. Maak de twee inhoudsversies, controleer selectie en overlap en voer een droge simulatie uit. Test met geautoriseerde proefontvangers beide versies, juiste links, afmeldingen, aankoopstop en rapportage. Activeer binnen de verzendopdracht en lees de opgeslagen instellingen terug. Bij een nieuwe onafhankelijke test gebruik je een aparte experimentcode.

Gebruik `python scripts/marketing.py 200 0.30 0.40` voor een eerste planning. Van 30% naar 40% vraagt hier ongeveer 356 meetbare personen per groep bij twee onafhankelijke proporties, tweezijdig 5% en 80% power. Zie [berekening voor twee proporties](https://www.stat.ethz.ch/R-manual/R-devel/library/stats/html/power.prop.test.html). Corrigeer de planning voor uitval en ontbrekende meting. Bij 200 totaal gaat het vaak om een verkenning. Verzamel zo nodig vooraf afgesproken vergelijkbare cohorten met nieuwe unieke deelnemers. Herhaalde waarnemingen bij dezelfde ontvangers zijn niet onafhankelijk.

Evalueer pas na het volledige meetvenster en plan. Controleer eerst verdeling, onvolledige events, verschil in dekking, overlap en uitval. Rapporteer beide tellers en noemers, verschil in procentpunten, onzekerheidsinterval en praktische relevantie. Gebruik een passende toets voor onafhankelijke proporties of een exacte methode bij schaarse aantallen. Bij herhaalde personen, tussentijdse analyses of meerdere toetsen pas je de opzet en methode aan. Een voorlopig hoogste waarde krijgt geen automatische uitrol. Bij onvoldoende bewijs behoud je de bestaande versie of leg je een nieuwe proef voor. Pauzeer bij schade volgens de opdracht. Verwerk een onderbouwde verbetering als nieuwe versie en behoud de historie.
