---
name: email-setup
description: "Richt betaalbare e-mail voor kleine ondernemers in of vervang hun mailingpakket. Gebruik bij klantdatabase, koop- en leadmails, website-opt-ins, nieuwsbrieven, opvolgreeksen, profielen, tracking, afmelden, bezorging en Google Postmaster Tools. Gebruik ook als e-maildashboard in de huisstijl, voor campagnerapporten, A/B-tests en automatische UTM-tags. Voor losse correspondentie of alleen campagnetekst is deze inrichting overbodig."
---

# E-mail inrichten

Skillcode: email-setup · Versie: 1.3.0

Neem beide waarden automatisch over als skill en skillversie bij feedback. Controleer bij start één keer [de openbare versie](https://raw.githubusercontent.com/OrlyVlotConsultancy/OrlyVlotConsultancy/email-setup/versie.json) of gebruik `python scripts/versie.py`. Vergelijk voor dezelfde skill de drie getallen op volgorde. Meld een nieuwere versie met de [download](https://github.com/OrlyVlotConsultancy/OrlyVlotConsultancy/tree/email-setup). Werk alleen bij binnen opdracht, behoud lokale wijzigingen en controleer na herladen. Zonder toegang blijft de check onbekend. Werk dan lokaal door.

Nederlands tenzij de gebruiker anders kiest.

Maak het voor de ondernemer mogelijk om zelf één nieuwsbrief te versturen, een contact terug te vinden en de opvolging veilig stil te zetten. Werk bij een deelvraag rechtstreeks aan dat onderdeel. Bij een praktijktest volg je de [feedbackgids](references/feedback.md) vanaf de start. Werk het rapport direct bij na de eerste bewezen livegang, een substantieel probleem, een blokkade en de afsluiting. Ook buiten een test zoek je bij substantiële problemen naar eerdere meldingen en geteste oplossingen. Verstuur alleen binnen de afgesproken feedbackroute. Publiceer nooit automatisch op GitHub. Gewoon gebruik verstuurt geen rapport.

## Direct bedienen en rapporteren

Bij vragen over prestaties ga je direct naar [Dashboard en optimalisatie](references/optimalisatie.md). Lees de gekozen campagne of automation uit, maak het visuele dashboard in de huisstijl en geef de eerstvolgende verbetering. Gebruik echte cijfers met bron en peildatum of lever een expliciet fictieve demo. De gebruiker hoeft geen dataformaat, trackingcodes of statistische termen te kennen.

Bij **elke marketingmail** verzorg je zelf de UTM-tags op geschikte links volgens dezelfde [werkwijze](references/optimalisatie.md). Controleer bij inrichting, planning én rapportage het volume per campagne of reeksstap. Stel vanaf 200 unieke inzetbare ontvangers een concrete A/B-test voor, standaard bij terugkerend bereik van 200 of meer. Richt deze binnen de opdracht in. Werk in de volgorde opens, doorklikken, verkoop. De grens is een aanleiding om te testen en zegt niets over de zekerheid van de uitslag.

## 1. Eerst de klantreis en de kosten

Breng uit de beschikbare bronnen de website, kassa, formulieren, afzender, antwoordmailbox, oude dienst, actieve stromen, aantallen per maand en piekdag, kosten, landen en beheerder in kaart. Gebruik uitsluitend de omgeving van deze ondernemer. Vraag bij gebrek aan context eerst wat iemand aanvraagt of koopt en wat diegene daarna moet ontvangen. Geef een concreet voorstel en stel alleen de belangrijkste ontbrekende vraag. Vermijd een technische intake voor een ondernemer die net begint.

Maak een kleine proef met fictieve gegevens. Toon per klantactie de beloofde mail, eventuele opvolging, stopreden en meetbaar resultaat. Schrijf één representatieve mail en laat zien wat de eigenaar straks bedient. Maak onderscheid tussen bevestigde feiten, aannames en keuzes. Kies met de [keuzehulp en migratie](references/keuze.md) de lichtste beheerbare oplossing. Begroot ook onderhoud. Een AI-skill begeleidt de bouw en bediening. Voor blijvende werking zijn opslag, een uitvoerder en een toegestane verzenddienst nodig die zonder open chat blijven werken.

## 2. Bouwen in de omgeving van de ondernemer

Werk beschikbare, afgesproken onderdelen daadwerkelijk uit in de gekozen dienst of projectbron. Regel ontbrekende toegang gebundeld bij de juiste eigenaar via de eigen inlogschermen. Gebruik minimale rechten, gescheiden test en productie en een secret store. Geen wachtwoorden in chat. Houd met name echte verzending, betaalde diensten, DNS-wijziging, activering en opzegging binnen de concrete opdracht. Hergebruik gegeven toestemming binnen die reikwijdte. Een voorbeeld, preview of import start geen mails.

- [Klantgegevens en uitvoering](references/gegevens.md) voor een besloten Sheet, bestaande dienst of Worker met D1, betrouwbare wachtrij, aankoopbewijs, voorkeuren en profielopbouw. Gebruik bij een eigen backend het [SQL-startschema](assets/start.sql).
- [Klantreizen en bediening](references/reizen.md) voor order, lead, verkoopreeks, nieuwsbrief, marketingkeuzes en dagelijks beheer.
- [Website en leadmagnet](references/website.md) bij een formulier of scan. Werk met **Maak een website** via het bestaande opt-in-contract. Lever de mailkant ook als de websiteskill elders draait.
- [Aflevering en meten](references/bezorging.md) voor de afzender, SPF, DKIM, DMARC, Google Postmaster Tools, klachten, afmelding en tracking. Gebruik dit ook vóór iedere eerste livegang.

Controleer actuele voorwaarden, productlimieten en toepasselijke regels bij de bron. Behandel aangevraagde levering, marketing per doel en persoonsgebonden meting als afzonderlijke beslissingen. Bij ontbrekend bewijs houd je de betreffende marketing of meting uit. Los een onzekere verzenduitkomst op via de bestaande poging.

## 3. Bewijzen en overdragen

Voer de relevante [proeven en overstap](references/keuze.md#proeven-en-overstap) uit. Meld per stroom wat is ontworpen, gebouwd, droog getest, ontvangen, live en teruggelezen. Benoem ontbrekend bewijs en de consequentie. Een agenda-item of opgeslagen reeks bewijst geen actieve planner. Toon de eigenaar waar die beheer, export, afmeldingen, fouten, antwoordmail en de pauzeknop vindt. Lever de gebruikte bron, maandlasten, herstelroute en resterende beslissingen. Geef bij een beperking de werkende onderdelen en maak het eerstvolgende ontbrekende onderdeel concreet.
