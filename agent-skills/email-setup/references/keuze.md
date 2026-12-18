# Keuze en overstap

## Kies per functie

| Situatie | Voorkeur | Wanneer veranderen |
| --- | --- | --- |
| De kassa verstuurt al een goed aankoopbewijs. Een kleine lijst krijgt af en toe nieuws. | Houd de kassa aan. Gebruik één passende verzenddienst met contacten, afmeldingen, formulieren en export. | Voeg eigen opslag alleen toe bij een aantoonbaar gemis. |
| Eén beheerder verwerkt sporadisch een aanvraag en wil een overzicht. | Besloten Google Sheet voor het register, met één schrijfroutine. Laat verzending, suppressies en geplande campagnes bij een geschikte dienst. | Bij parallelle schrijvers, meerdere bronnen of tijdkritische stappen wordt dit kwetsbaar. |
| Scan, betaling en afmelding veranderen elkaars opvolging en de bestaande dienst kan dat niet betrouwbaar. | Een Worker met D1 als centrale administratie en een ondersteunde transportdienst. Eventueel alleen een leesweergave in Sheets. | Kies dit alleen met een onderhoudsroute voor code, sleutels, storingen en herstel. |

Onderzoek eerst de bestaande licenties en een eenvoudige beheerde optie. Controleer bij de aanbieder of de gekozen dienst marketing én transacties toestaat, welke functies in het tarief vallen, piekcapaciteit, webhooks, afmelden, domeinverificatie, EU-verwerking, export en ondersteuning. Kies zo nodig per soort mail een aparte route met gedeelde uitsluitingen. Een spreadsheet of database verzendt zelf niets. Een mailbox met BCC is geen campagnebeheer. Bij Apps Script controleer je de [actuele quota](https://developers.google.com/apps-script/guides/services/quotas), de identiteit van de uitvoerder en wat er bij overschrijding gebeurt.

Bereken maandelijks het aantal ordermails + aanvragen + verwachte opvolgstappen + nieuwsbrieven × netto ontvangers + tests. Reken apart met de grootste verzenddag, groei en de prijs per aantal opgeslagen contacten. Vergelijk huidige factuur met vast tarief + verbruik + beheeruren × uurtarief, benoem eenmalige overstapkosten, btw-basis, bron en peildatum. Terugverdientijd is eenmalige kosten gedeeld door positieve maandbesparing. Bij ontbrekende prijzen geef je een bereik of formule. Als de besparing klein is en er geen beheerder is, adviseer vereenvoudigen binnen het bestaande pakket. Laat de ondernemer de gevolgen voor bediening zien.

## Migreren zonder opnieuw te beginnen

1. Leg bron, eigenaar, importmoment, tijdzone, actieve formulieren, afzenders, domeininstellingen, koppelingen, templates, doelgroepen, lopende stappen en geplande batches vast. Controleer welke oude download-, bevestigings- en afmeldlinks na opzegging blijven werken.
2. Exporteer in een afgeschermde omgeving ook toestemmingsbewijs met tekst en datum, bezwaren, bounces, klachten, eerdere verzendingen en de eerstvolgende stap. Maak een herstelbare kopie en beproef teruglezen. Vraag ontbrekende suppressies bij de leverancier op. Houd marketing voor de betrokken import uit tot de uitsluitingen volledig zijn gecontroleerd. Bewaar alleen wat nodig is.
3. Importeer blokkades eerst in een omgeving zonder actieve triggers. Koppel bronvelden expliciet. Toon aantallen voor bronregels, unieke adressen, duplicaten, ongeldig, uitgesloten, onbekend en inzetbaar per doel met wederzijds uitsluitende redenen. Controleer een steekproef en herhaal de import zonder nieuwe deelnames. Een ontbrekend opt-inbewijs blijft onbekend. Geen herbevestigingscampagne naar twijfelgevallen.
4. Houd per stroom één actieve verzender. Laat lopende reeksen waar passend op de oude route uitlopen of migreer hun bewezen positie. Bij onduidelijkheid pauzeren. Verwerk afmeldingen van beide systemen direct en controleer vlak voor omschakeling de laatste wijzigingen.

## Proeven en overstap

Gebruik een geïsoleerde proef met fictieve adressen en een lokale mailopvang of provider-sandbox. Een echte proef gaat alleen naar de geautoriseerde testontvanger. Bewaar per proef omgeving, configuratieversie, verwacht, waargenomen, tijdstip en veilige bewijsreferentie.

| Proef | Verwacht |
| --- | --- |
| Dubbele formulier-POST, dubbele betaalwebhook met ander event-ID, twee planners tegelijk | Per geldige klantactie één logische mail, één verzendpoging tegelijk. |
| Foutieve handtekening, mislukte betaling, alleen bedankpagina | Geen betaalde status of ordermail. |
| Lead zonder marketingkeuze, bevestiging verlopen, oude import na afmelding | Alleen toegezegde levering waar toepasselijk. Geen nieuwe marketing. |
| Relevante aankoop, refund, persoonlijk antwoord, afmelding na selectie, klacht, harde bounce | Stop, pauze of blokkade volgens de afgesproken reiskaart. Bewijs dat de volgende uitvoering dit ziet. |
| Provider-time-out na inzending, uitgevallen planner, dubbele of late providerstatus | Onzeker apart, geen blind herhalen of inhaalpiek. Toon herstelbewijs. |
| Meting uit, ingetrokken of gestoord | Geen ongeoorloofde meetverzoeken of eventopslag. Noodzakelijke levering blijft apart. |
| Ontvangen mail op mobiel, tekstvariant, antwoorden en afmelden | Juiste afzender, werkende links, antwoord in bewaakte inbox en uitsluiting ook bij volgende selectie. |

Controleer voor omschakeling een geautoriseerde echte proef per afwijkende route, inclusief planner zonder open chat. Test pauzeren en herstellen. Bevries oude triggers per stroom, verwerk het verschil, activeer de overeengekomen versie en controleer de eerste echte uitkomsten. Bij dubbele mails, verkeerde selectie, defecte afmelding of authenticatiefout pauzeer je de getroffen route binnen je bevoegdheid. Bewaar ontvangsten, synchroniseer nieuwe uitsluitingen, controleer open pogingen en herstel de vorige route uitsluitend voor resterend werk. Zeg het oude pakket pas op binnen opdracht, na controle van herstel, exports, oude links, resterende deelnemers en factuurtermijn. Plan een evaluatiemoment met de eigenaar. Claim geen doorlopende bewaking zonder werkende monitoring.
