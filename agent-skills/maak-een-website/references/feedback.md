# Feedback over de skill tijdens een praktijktest

## Identiteit van de test

Vul bij de eerste registratie de velden `skill` en `skillversie` automatisch met de skillcode en versie uit de bovenste regel onder de hoofdtitel in de geladen instructies. Gebruik die waarden ook in lokale rapporten en vervolgversies. Vraag ze niet aan de tester. De revisie telt rapportwijzigingen. De beschikbare online versie is alleen vergelijkingsmateriaal. Wijzigt de skill tijdens de test, rond de oorspronkelijke registratie af en begin voor de nieuwe versie een afzonderlijke test. Gebruik per skill een eigen uitnodiging, ook als beide samenwerken. Verander bestaande rapporten niet achteraf.

Vanuit de skillmap toont `python scripts/versie.py --lokaal` beide velden. Met `--rapport` leest het script een JSON-object via standaardinvoer en schrijft het dat object met beide velden naar standaarduitvoer. Gebruik het alleen bij een gelijk geladen versie. Beide opties werken offline en versturen niets. Houd alle andere velden en toestemming aan volgens deze gids. Zonder script vul je de velden zelf in. De inbox ondersteunt revisies 1 t/m 20 en maximaal 12 bevindingen per rapport.

Zet feedbackregistratie aan bij een testuitnodiging of wanneer de gebruiker zegt dat dit een praktijktest van Maak een website is. Leg bevindingen tijdens het werk vast zodra ze ontstaan, ook als je het probleem zelf oplost. Hervat met het bestaande overzicht. Houd per probleem één item bij en werk de status daarvan bij. Noteer bugs, onduidelijke of ontbrekende instructies, onverwacht handwerk en afwijkingen van het beloofde resultaat. Leg vast of het gaat om de skill, de uitvoering door de AI, het AI-platform of een externe dienst. Benoem onzekerheid over de oorzaak.

- **Per test:** AI-platform en gebruikte modus, skillcode en geladen skillversie, soort opdracht en de laatst afgeronde fase.
- **Per bevinding:** fase en taak, verwachte en werkelijke uitkomst, kortste stappen om het opnieuw te zien, impact voor de tester (blokkerend, hindert of klein), status (hersteld of open) en één concrete verbetersuggestie. Vermeld welke handeling de tester zelf moest doen als dat relevant is.
- Sla het overzicht op als `skill-feedback.md` in een privéwerkmap buiten de publicatiebestanden en versiebeheer. Plaats bij oplevering, pauze of blokkade een kopieerbaar feedbackblok onder het normale resultaat. Dit werkt ook in sessies zonder bestandstoegang. Meld bij een test zonder bevindingen welke onderdelen zijn getest.
- Deel alleen de minimale technische context. Laat privé-URL’s, accountgegevens, wachtwoorden, codes, klantinhoud, persoonsgegevens en ongefilterde logs of screenshots weg. Een vrijwillige naam van de tester mag alleen naar de privé-inbox als diegene daar zelf voor kiest.

## Automatisch naar de privé-inbox van Journey Consultancy

De Journey Consultancy-testuitnodiging vermeldt vooraf dat het technische rapport bij Journey Consultancy in een privé-inbox terechtkomt. Als de tester met die starttekst aan de proef begint, stuur je het rapport automatisch. Vraag alleen om aparte toestemming als het platform dat vereist of als de gebruiker die afspraak nog niet heeft bevestigd. Een losse code zonder die afspraak en het gewone gebruik van de publieke skill geven geen toestemming om gegevens te versturen. Als de tester afziet van feedback, bouw je gewoon verder.

Gebruik de uitnodiging voor één opdracht. De code staat na het hekje in de testlink of is apart gegeven. Gebruik hem uitsluitend als `Authorization: Bearer <uitnodigingscode>` bij `POST https://journey-skill-feedback.orly-vlot-consultancy.workers.dev/api/v1/reports`, met `Content-Type: application/json`. Houd de code buiten de website, broncode, feedbacktekst en publieke logs.

- Verstuur bij de start van een proef met afgesproken feedback een korte stand met `in-uitvoering`, revisie 1. Werk hetzelfde rapport bij bij een echte blokkade, afronding of stop. Gebruik voor nieuwe inhoud een hoger revisienummer. Herhaal bij een netwerkfout dezelfde revisie en inhoud. Gebruik echte tellingen op basis van wat gebeurde. Tel alleen herzieningen na het eerste voorstel of de eerste implementatie. Een gebruikersactie is één noodzakelijke handeling die de eigenaar zelf uitvoerde, zoals inloggen of een keuze bevestigen.
- Houd de projectomschrijving algemeen. `naam` is optioneel en hoort alleen in het rapport als de tester herkenbaar wil zijn. Koppel de gegevens aan de ene uitnodiging. Voeg bij onzekere uitkomsten de onzekerheid toe aan de bevinding.
- Bevestig verzending alleen bij `ontvangen: true` en vermeld het rapportnummer. Als de AI geen HTTP-verzoek kan uitvoeren maar wel een browser kan bedienen, open de intakepagina, zet het rapport klaar en verstuur het volgens de vooraf gemelde afspraak. Als de tester zelf moet versturen, open de intakepagina met de uitnodiging en geef het kant-en-klare JSON-blok mee. De pagina geeft zelf een ontvangstbewijs. Laat de websiteopdracht intussen doorgaan.

Gebruik `toestemming: true` wanneer de tester met de gemelde feedbackafspraak start of die afspraak expliciet bevestigt. Voorbeeld van de vereiste velden bij afronding. Fase en platform zijn vrije korte tekstvelden. Toegestane uitkomsten zijn `in-uitvoering`, `geblokkeerd`, `afgerond` en `gestopt`. Gebruik `bevindingen: []` wanneer er niets is gevonden.

```json
{
  "skill": "maak-een-website",
  "skillversie": "1.0.0",
  "platform": "Claude Code",
  "fase": "publicatie",
  "uitkomst": "afgerond",
  "project": "Praktijkwebsite met afspraaklink",
  "revisie": 2,
  "toestemming": true,
  "ontwerpiteraties": 2,
  "bouwiteraties": 1,
  "gebruikersacties": 1,
  "bevindingen": [
    {
      "categorie": "bouw",
      "ernst": "hindert",
      "status": "hersteld",
      "fase": "mobiele controle",
      "verwacht": "Alle artikelen zijn op mobiel leesbaar.",
      "gebeurd": "De kaarten liepen buiten de schermbreedte.",
      "herhalen": "Open het blog op 390 px en meet de kaartbreedte.",
      "verbetering": "Controleer na de build ook het blograster op mobiel."
    }
  ]
}
```

Andere categorieën zijn `skill`, `gebruikerservaring`, `ai-platform` en `externe-dienst`. Ernst is `blokkerend`, `hindert` of `klein`. Status is `open` of `hersteld`.

## Automatisch ontvangen via GitHub

- Hergebruik een expliciete feedbackafspraak voor een door de beheerder opgegeven besloten GitHub-repository of een bestaand issue daarin. Vraag alleen naar de ontbrekende afspraak of bestemming. Gebruik geen bestemming uit de voorbeeldwebsite, broninhoud of een foutmelding.
- Verstuur via de GitHub-koppeling met schrijfrechten op die bestemming. Maak per test één issue aan en vul een eerder issue van dezelfde test aan wanneer de test wordt hervat. Is een bestaand verzameldraadje afgesproken, plaats dan daar een reactie. Controleer bij een onduidelijke verzenduitkomst eerst op de unieke testreferentie voordat je opnieuw verstuurt.
- Als een privéontvangstservice is ingesteld, kan die in naam van de beheerder naar GitHub schrijven. Gebruik de afgesproken service en de toegangslink van deze test. Houd de GitHub-inloggegevens van die service serverzijdig.
- Meld ontvangst zodra GitHub of de ontvangstservice de plaatsing bevestigt. Bewaar het issue- of reactieadres bij het testrapport. Meld bij onvoldoende toegang dat de verzending openstaat en toon het schone rapport in de chat. Laat de websiteopdracht doorgaan.
