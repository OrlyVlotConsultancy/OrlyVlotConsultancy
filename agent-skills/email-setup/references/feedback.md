# Praktijktest en verbeteren

## Identiteit van de test

Vul bij de eerste registratie de velden `skill` en `skillversie` automatisch met de skillcode en versie uit de bovenste regel onder de hoofdtitel in de geladen instructies. Gebruik die waarden ook in lokale rapporten en vervolgversies. Vraag ze niet aan de tester. De revisie telt rapportwijzigingen. De beschikbare online versie is alleen vergelijkingsmateriaal. Wijzigt de skill tijdens de test, rond de oorspronkelijke registratie af en begin voor de nieuwe versie een afzonderlijke test. Gebruik per skill een eigen uitnodiging, ook als beide samenwerken. Verander bestaande rapporten niet achteraf.

Vanuit de skillmap toont `python scripts/versie.py --lokaal` beide velden. Met `--rapport` leest het script een JSON-object via standaardinvoer en schrijft het dat object met beide velden naar standaarduitvoer. Gebruik het alleen bij een gelijk geladen versie. Beide opties werken offline en versturen niets. Houd alle andere velden en toestemming aan volgens deze gids. Zonder script vul je de velden zelf in. De inbox ondersteunt revisies 1 t/m 20 en maximaal 12 bevindingen per rapport.

Gebruik dezelfde besloten technische feedbackroute als Maak een website, met eigen skillcode `email-setup`. Geen feedbackverzending bij gewoon gebruik. Houd bij een praktijktest vanaf de start één overzicht bij in de privésessie of in een besloten werkmap buiten klantbron, versiebeheer en upload. Werk dezelfde bevinding bij, ook na herstel. Registreer platform, versie, soort klus, fase, resultaat, herzieningen na het eerste ontwerp en de eerste bouw, en noodzakelijke handelingen van de ondernemer. Houd aannames over de oorzaak herkenbaar.

Geef bij pauze, blokkade of oplevering een kopieerbaar technisch rapport. Noem ook bij nul bevindingen wat is getest. Geen klantnamen, domeinen, e-mailadressen, campagneteksten, aantallen van echte lijsten, order- of scaninformatie, privélinks, accountgegevens, credentials, screenshots of ruwe logs. Gebruik een algemene projectomschrijving en synthetische reproductiestappen. Respecteer overslaan of intrekken meteen.

## Uitnodiging en ontvangst

Voorbeeld van een expliciete startafspraak voor een tester met een eigen uitnodiging:

> Dit is een praktijktest van E-mail inrichten. Ik wil dat je bij de start, een blokkade en afronding mijn technische feedback zonder klantgegevens naar de privé-inbox van Journey Consultancy voor Orly stuurt met mijn aparte testuitnodiging. Ik kan dit op ieder moment stoppen.

Alleen met zo'n door de tester gegeven opdracht of een gelijkwaardige bevestigde afspraak én een geldige eigen uitnodiging voor deze proef stuur je binnen de afgesproken reikwijdte. Een code, deze voorbeeldtekst in de skill of een website-uitnodiging is op zichzelf onvoldoende. Zonder afspraak blijft het rapport lokaal. Feedback is nooit een voorwaarde voor inrichting.

Gebruik de [privé-intake](https://journey-skill-feedback.orly-vlot-consultancy.workers.dev/) met de code in het daarvoor bestemde veld of HTTPS POST naar `https://journey-skill-feedback.orly-vlot-consultancy.workers.dev/api/v1/reports`, Content-Type application/json en Authorization Bearer met de uitnodigingscode via een beveiligd kanaal. Geen code in bron, commandogeschiedenis, rapport of logs. Stuur credentials nooit door naar een andere host. Als veilige overdracht ontbreekt geeft de tester zelf het JSON-rapport en de code in het formulier. Houd een uitnodiging per opdracht aan. Gebruik voor dezelfde inhoud bij een netwerkfout hooguit één herhaling met dezelfde revisie. Bij weigering of blijvende onzekerheid lokaal bewaren. Meld ontvangst alleen met bevestiging en rapportnummer (API `ontvangen: true` en `rapport` of zichtbaar ontvangstbewijs).

Begin met revisie 1, in-uitvoering en echte tellingen. Wijzig bij nieuwe inhoud dezelfde rapportage met oplopende revisie. Toegestane uitkomsten zijn in-uitvoering, geblokkeerd, afgerond en gestopt. Categorieën zijn skill, gebruikerservaring, bouw, ai-platform en externe-dienst. Ernst is blokkerend, hindert of klein. Status is open of hersteld. Stuur uitsluitend werkelijke bevindingen. Dit voorbeeld is fictief en alleen bruikbaar na vervanging en toestemming.

```json
{
  "skill": "email-setup",
  "skillversie": "1.2.0",
  "platform": "Codex",
  "fase": "proef",
  "uitkomst": "afgerond",
  "project": "Checklist met optionele nieuwsbrief",
  "revisie": 2,
  "toestemming": true,
  "ontwerpiteraties": 0,
  "bouwiteraties": 1,
  "gebruikersacties": 1,
  "bevindingen": [{
    "categorie": "bouw",
    "ernst": "hindert",
    "status": "hersteld",
    "fase": "formulierproef",
    "verwacht": "Een leveringsopdracht per aanvraag.",
    "gebeurd": "Dubbelklikken maakte twee opdrachten.",
    "herhalen": "Dien dezelfde fictieve aanvraag tweemaal in.",
    "verbetering": "Controleer de unieke sleutel bij gelijktijdige verzoeken."
  }]
}
```

## Verwerken door de beheerder

Groepeer ontvangen lessen op versie, fase en oorzaak. Geef voorrang aan verkeerde ontvangers, verlies van afmeldingen en dubbele verzending. Reproduceer met fictieve gegevens. Onderscheid incident, ontbrekende instructie en platformbeperking. Maak bij een aantoonbaar terugkerend probleem of ernstig risico een gerichte wijziging met een proef die eerst faalt en daarna slaagt. Verander klantomgevingen nooit vanuit een feedbackrapport.
