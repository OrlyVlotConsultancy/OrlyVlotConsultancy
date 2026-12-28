# Uitvoering in Meta

## Controleer de omgeving

Verifieer bedrijfsportfolio, advertentieaccount en ID, rechten, valuta, accounttijdzone, betaalstatus, limieten, Facebook-pagina, Instagram-identiteit, dataset of pixel, gekoppeld domein, app of catalogus. Check accountmeldingen en bijzondere advertentiecategorieën. Leg actuele instellingen van campagne, advertentieset, advertentie en relevante regels vast. Werk met ID’s en namen. Gebruik een bestaande passende structuur wanneer gevraagd. Controleer of dupliceren oude media, UTM’s, regels of publieken overneemt.

Open de actuele [Meta-advertentiestandaarden](https://transparency.meta.com/policies/ad-standards/) en accountmeldingen bij gevoelige onderwerpen of onduidelijkheid. Controleer welke events, doelgroepen en brongegevens het account werkelijk mag gebruiken. Verwerk geen medische kenmerken, vrije formuliertekst of persoonsgegevens in URL’s, parameters, extra eventvelden of namen. Gebruik uitsluitend toegestane gegevens, rechten en toestemmingsinstellingen. Bij beperkingen kies je een aantoonbaar toegestane route of laat je de stap open. Geen omleiding via een anders genoemd event. Een klantenlijst uploaden vraagt een eigen opdracht en geldige gegevensbron.

## Bouwplan per niveau

- **Campagne.** Noteer naam, doel, kooptype, categorie, experiment, budgetniveau en verdeling. Verkoop via een website kan ook bij een app als product horen. Kies app-promotie bij de beoogde app-gebeurtenis, leads bij een formulier of andere leadroute. Controleer bij leads bestemming, opvolging, kwalificatie en uiteindelijke verkoop. Bij bereik of verkeer rapporteer je de gekozen relevante uitkomst.
- **Advertentieset.** Noteer bestemming, dataset, conversie, prestatiedoel, biedstrategie, eventueel ROAS-doel, attributievenster, dag- of looptijdbudget op het juiste niveau, start en einde met tijdzone, land, taal, leeftijd, inclusies, uitsluitingen, plaatsingen, uitbreiding en waar gevraagd betaler en begunstigde. Controleer bron en betrouwbaarheid van waardedata voordat je op waarde biedt. Bij onvoldoende data leg je het alternatief en gevolg voor. Optimalisatie op aankoopvolume, waardedoel en budgetregel zijn drie aparte keuzes.
- **Advertentie.** Noteer identiteit, nieuw of bestaand bericht, formaat, mediatoewijzing per plaatsing, tekstsets, kop, beschrijving, CTA, primaire en eventuele kaartbestemmingen, meetparameters en dataset. Controleer automatische vertalingen, muziekinvoeging, verbeteringen, uitsneden, links en platformvarianten op merk en claim. Controleer de daadwerkelijk ingestelde combinatie in de mobiele previews.
- Tel budgetten slechts één keer. Bereken de totale blootstelling over de looptijd inclusief reeds uitgegeven bedrag, andere geplande wijzigingen en het hoogste toegestane groeipad. Een gemiddeld dagbudget is geen garantie van een harde daglimiet. Leg een harde grens vast waar het platform die werkelijk afdwingt. Controleer bij een datum exact of die dag inbegrepen is. Een eindtijd om 00.00 sluit de volgende verkoopdag vanaf het begin uit.

## Doelgroepen en uitsluitingen

Maak per set een matrix met bron-ID, definitie, venster, opname of uitsluiting, hard criterium of suggestie, omvang indien beschikbaar, laatste update, overlap, status en bewijs na heropenen. Inspecteer de actuele [Advantage+ instellingen](https://business-auth.facebook.com/business/ads/meta-advantage-plus/audience). Een suggestie kan uitbreiding toelaten.

| Route | Opnemen | Uitsluiten en verifiëren |
|---|---|---|
| Acquisitie | Geschikte nieuwe mensen binnen afgesproken markt, eventueel een toegestane vergelijkbare doelgroep | Bij gescheiden routes de volledige warme groep en alle relevante kopers. Controleer het verschil tussen selectie en harde uitsluiting. |
| Retargeting | Toegestane recente bezoekers, kassabezoekers zonder aankoop, relevante leads en betrokken volgers. Kies vensters per koopcyclus. | Alle relevante kopers en overlappende segmenten bij een onderverdeling. Controleer of uitbreiding buiten warm publiek kan optreden. |
| Bestaande klant | Alleen passende klanten bij een expliciete vervolgactie | Al in bezit van de aangeboden upgrade, ongeschikte klanten en relevante blokkades. |
| Leadgeneratie | Geschikte geïnteresseerden | Bestaande inschrijvers voor exact deze actie, kopers en overige afgesproken uitsluitingen. |

Maak waar mogelijk een dynamische kopersgroep vóór de eerste verkoop. Controleer toegestane Purchase-bron, product en alle routes inclusief alternatieve kassa, handmatige en eerdere klanten waar relevant. Controleer AND/OR-logica. Twee verschillende eindpagina’s hoeven nooit allebei te worden bezocht. Een bedankpagina kan ook zonder betaling worden geladen. Gebruik gefilterde betaalbevestiging waar mogelijk, verifieer of filters echt werken en noteer eventuele vertraging of te kleine groepen. Controleer na de eerste echte transactie opnieuw. Een ingestelde uitsluiting bewijst geen volledige dekking. Als strikte scheiding gevraagd is en het account die niet kan bieden, meld de beperking vóór activering.

## Meetplan en controle

1. Bewaar per advertentie de hoofd-URL en uiteindelijke meet-URL. Gebruik de bestaande conventie, bijvoorbeeld utm_source=facebook&utm_medium=paid_social&utm_campaign=nj27&utm_content=ac01_v03. Gebruik herkenbare stabiele ID’s en aparte bronwaarden voor e-mail en organisch. Controleer eventuele dynamische velden in het account en hun werkelijke invulling na een klik. Houd de bestaande A/B-verdeling en parameters intact. Zie [Google Analytics over herkomst](https://support.google.com/analytics/answer/11242870?hl=nl).
2. Controleer elke advertentie en kaart, inclusief gekopieerde uitzonderingen. Volg de route op mobiel door omleidingen, cookiekeuze, A/B-variant, kassa, betaalstap en terugkeer. Controleer op ontbrekende of dubbele parameters, interne UTM-overschrijving en foutieve verwijzers bij domeinwissels. Lees ontvangst in de passende analysetool terug. Een URL in een invoerveld is nog geen geregistreerde sessie.
3. Controleer in de toegestane testomgeving paginaweergave, checkoutstart, lead of betaalde order. Verifieer eventnaam, tijd, valuta, afgesproken bedrag inclusief gekozen extra’s, teststatus en eenmaligheid bij herladen. Controleer bij browser en server dezelfde eventnaam en unieke gedeelde event-ID voor dezelfde conversie. Gebruik voor verschillende transacties verschillende ID’s. Zie [Meta Conversions API](https://developers.facebook.com/docs/marketing-api/conversions-api/). Controleer ook een afgebroken of mislukte betaling. Gebruik een echte betaalactie alleen met afzonderlijke bevoegdheid.
4. Verifieer orderstatus en afleverpad, tags, uitsluiting uit verkoopmails, code of toegang, orderbevestiging, eventuele voorraad en verzending. Herhaal voor een eerder geregistreerde klant en optionele toevoeging indien relevant. Houd testorders uit de cijfers.
5. Heropen ieder opgeslagen object. Lees alle drie niveaus, media per plaatsing, uitsluitingen, tijdzone, URL’s en regels terug. Controleer het verschil met het productieregister en het aantal objecten in de publicatiewachtrij. Geen algemene opdracht om andermans openstaande wijzigingen mee te publiceren. Bij een time-out eerst het resultaat en duplicaten controleren. Herhaal geen onzekere mutatie.

## Productiecontrole met CSV

Maak vanuit de afgesproken lijst plan.csv en vanuit de werkelijk heropende media heropend.csv. Gebruik UTF-8, puntkomma’s en per set een unieke publiekscode. Zet bij kaarten ook het kaartnummer in plaatsing. Gebruik per advertentie een eigen variantcode. De eerste regel van het plan is `publiek;variant;plaatsing;bestand;meeturl`. Voeg in het tweede bestand als laatste kolom `advertentie_id` toe. Gebruik geen klantgegevens. Vergelijk op dezelfde definitie van de volledige URL, inclusief parameters.

Draai vanuit de skillmap `python scripts/controle.py plan.csv heropend.csv`. Een foutcode betekent handmatig nalopen. Het script signaleert ontbrekende, afwijkende en dubbele regels, ID-conflicten, onvolledige UTM’s en onopgeloste variabelen. Beoordeel een bewust afwijkende meetconventie apart. Geen meldingen betekent alleen dat de aangeleverde velden overeenkomen. Inspecteer beeldinhoud, werkelijke redirects, meting, status en regels afzonderlijk.

## Publicatie en bewijs

Geef vooraf een beknopt overzicht van wat precies gepubliceerd of aangepast zou worden, inclusief uitgaven, eindtijd en risico. Controleer of de opdracht die concrete stap dekt. Publiceer uitsluitend bedoelde objecten. Na publicatie opnieuw openen en per niveau status, review, eventuele fouten, starttijd en eerste levering verifiëren. Gebruik afzonderlijk concept, ingediend, in beoordeling, gepland, afgekeurd, gepauzeerd, actief zonder bewezen levering, levert en beëindigd. Een schakelaar of foutloze validatie volstaat niet. Bij een onverwachte wijziging stop je de reeks, leg je de stand vast en herstel je alleen binnen de verleende bevoegdheid.
