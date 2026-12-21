# E-mail inrichten

Een AI-skill van Journey Consultancy voor kleine ondernemers. Breng je mailkosten in kaart, regel wat iemand krijgt na een aankoop of aanvraag en bekijk welke mails bijdragen aan verkoop. De skill helpt je bestaande diensten te koppelen en je verzendprogramma te vereenvoudigen of te vervangen. Voor automatische verzending blijven een uitvoerder, opslag en een geschikte verzenddienst nodig.

**Versie 1.6.0** · [Download de skill](https://raw.githubusercontent.com/OrlyVlotConsultancy/OrlyVlotConsultancy/email-setup/installeren/email-setup.zip) · [Instructies voor een gewone chat](browser-instructies.txt) · [Voorbeelddashboard downloaden](https://raw.githubusercontent.com/OrlyVlotConsultancy/OrlyVlotConsultancy/email-setup/voorbeeld-dashboard.html)

## Geef deze opdracht aan je AI-agent

> Installeer en gebruik E-mail inrichten via https://raw.githubusercontent.com/OrlyVlotConsultancy/OrlyVlotConsultancy/email-setup/START-HIER.md voor [mijn website]. Stel dit waar mogelijk in als doorlopend doel. Regel mijn e-mail van begin tot eind. Zoek en herstel de benodigde koppelingen en begeleid me bij het verlenen van toegang. Je mag mijn instellingen bekijken, concepten maken en zonder extra kosten met fictieve gegevens testen. Begin direct.

Vul je website in. Je agent maakt een plan en begint direct. Hij zoekt bruikbare koppelingen, onderzoekt storingen en zet de juiste stap voor toegang klaar. Na jouw bevestiging controleert hij zelf of de koppeling werkt. Je logt zelf in bij de dienst en beslist over nog niet afgesproken kosten, verzending en livegang. De agent houdt bij welke onderdelen echt werken. Een doorlopend doel is afhankelijk van de mogelijkheden van je agent.

**Voor de agent** — Lees [Start hier](START-HIER.md) bij een installatie- of uitvoeropdracht. Gebruik de bestaande installatie of controleer de download. Lees meteen [de skill](agent-skills/email-setup/SKILL.md) en bij inrichting [de uitvoeringsroute](agent-skills/email-setup/references/uitvoering.md). Volg de gegeven opdracht en begin in dezelfde beurt met de uitvoering.

## Als je agent niet zelf kan installeren

| Waar werk je? | Zo start je |
| --- | --- |
| ChatGPT | Upload de ZIP bij Skills als je werkruimte dat ondersteunt. Je kunt ook [browser-instructies.txt](browser-instructies.txt) bij een gesprek voegen. |
| Eigen GPT | Plak [de GPT-instructies](web-gpt-instructies.txt) in Instructions en voeg [browser-instructies.txt](browser-instructies.txt) toe aan Knowledge. Voor lokale analyses en een downloadbaar dashboard is uitvoering van code nodig. |
| Codex | Pak de ZIP uit en zet de map `email-setup` in `~/.codex/skills/` of in de projectmap `.agents/skills/`. Gebruik `$email-setup` in een nieuwe chat. |
| Andere AI | Gebruik de chatinstructies of installeer de [skillmap](agent-skills/email-setup) in een omgeving die Agent Skills ondersteunt. |

Zonder permanente installatie kun je de [volledige chatinstructies](https://raw.githubusercontent.com/OrlyVlotConsultancy/OrlyVlotConsultancy/email-setup/browser-instructies.txt) als bestand toevoegen. Laat je agent daarmee meteen beginnen. Wat hij zelf kan bouwen en controleren hangt af van zijn toegang. Geef nooit wachtwoorden, codes of klantlijsten mee in een openbare chat.

## Wat je daarna kunt doen

- Vergelijk een bestaande verzenddienst, een besloten Google Sheet en een eigen database in Cloudflare D1.
- Koppel een leadmagnet aan [Maak een website](https://github.com/OrlyVlotConsultancy/OrlyVlotConsultancy/tree/maak-een-website) via het [opt-in-contract](agent-skills/email-setup/references/website.md). De agent hergebruikt de campagnecode en regelt de eerstvolgende stap voor beide. Houd levering, marketing en persoonlijke meting apart.
- Beheer aankoopmail, opvolging, nieuwsbrieven, afmeldingen, bezorging en Google Postmaster Tools.
- Laat de AI campagnelinks voorzien van UTM-tags, A/B-tests voorstellen vanaf 200 ontvangers en een [dashboard in je huisstijl](agent-skills/email-setup/references/optimalisatie.md) maken. Open het gedownloade HTML-voorbeeld lokaal in een browser. Het bevat fictieve cijfers.

## Praktijktest en feedback

Vraag de AI tijdens een praktijktest om een kort technisch rapport met problemen, herstel, handmatige stappen en verbeteringen. Gewoon gebruik verstuurt geen rapport. Met een eigen uitnodiging voor E-mail inrichten en jouw expliciete opdracht kan de AI het rapport bij Journey Consultancy indienen. Je kunt ook het [besloten feedbackformulier](https://journey-skill-feedback.orly-vlot-consultancy.workers.dev/) gebruiken. Deel geen persoonsgegevens, codes of klantgegevens in het rapport of in GitHub-issues. Een uitnodiging hoort bij één test. Zie de [feedbackinstructies](agent-skills/email-setup/references/feedback.md).

## Lokale controle

Voer vanuit de uitgepakte skillmap met Python 3.9 of hoger de volgende opdrachten uit.

```sh
python -B scripts/proef.py
python -B scripts/dashboard.py assets/voorbeeld.json rapport.html
```

Deze controles gebruiken fictieve gegevens. Echte aflevering, koppelingen en activering moeten per ondernemer worden getest.

## Versie en updates

Bij een praktijktest voegt de AI de skillcode en de geladen versie toe aan het rapport. Een updatecontrole raadpleegt alleen het openbare [versiebestand](versie.json). Hierbij gaan geen rapportvelden of klantgegevens mee. Voer vanuit de skillmap `python scripts/versie.py` uit om zelf te vergelijken, of gebruik `--lokaal` zonder internet. Bij een update laad je de nieuwe skill of vervang je de instructies en kennisbestanden samen. Bij eerder gedownloade exemplaren zonder deze controle is eerst eenmalig de nieuwe versie nodig.

Wijzig bij een release de versie in SKILL.md, het feedbackvoorbeeld, de instructies en de eventuele pluginmanifesten samen. Bouw de ZIP opnieuw, bereken de SHA-256 van de uiteindelijke ZIP en publiceer die in versie.json in dezelfde commit.

## Is je probleem al opgelost?

[Zoek in open en gesloten meldingen](https://github.com/OrlyVlotConsultancy/OrlyVlotConsultancy/issues?q=is%3Aissue+%22email-setup%22). Bekijk ook de reacties. Zie je hetzelfde probleem, reageer dan bij de bestaande melding met je versie en wat je al hebt geprobeerd. Een beheerder kan daar de oplossing plaatsen. Volg de melding op GitHub om reacties te ontvangen.

[Nieuwe openbare melding voorbereiden](https://github.com/OrlyVlotConsultancy/OrlyVlotConsultancy/issues/new?title=%5Bemail-setup%5D+&body=Skill%3A+email-setup%0AVersie%3A+1.6.0%0A%0ABeschrijf+hieronder+alleen+een+openbaar+technisch+voorbeeld.+Laat+klantgegevens%2C+priv%C3%A9links+en+toegangscodes+weg.%0A%0AProbleemcode+en+stap%3A%0AWat+verwachtte+je%3F%0AWat+gebeurde+er%3F%0AHoe+is+het+met+fictieve+gegevens+te+herhalen%3F%0AWat+heb+je+al+geprobeerd%3F). Controleer je tekst vóór je die plaatst. Deel alleen een algemeen voorbeeld. Iedereen kan dit lezen. Houd privérapporten, codes, klantgegevens en interne links buiten GitHub.

Tijdens een afgesproken praktijktest houdt de AI één rapport bij. Bij de start, eerste gecontroleerde livegang, een substantieel probleem, blokkade en afsluiting werkt ze de stand bij. Rechtstreeks verzenden naar de privé-inbox gebeurt alleen met een passende afspraak en eigen uitnodiging. Ook een gemeld privéprobleem verschijnt nooit automatisch op GitHub.
