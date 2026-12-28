# Prijzen, resultaat en saldo

Haal bedragen uit de actuele afspraken, kassa, orderrapporten en het advertentieaccount. Geef per regel bron, peildatum, valuta, btw-basis, betalende partij, status en onzekerheid. Scheid klantprijs, gefactureerde btw, refunds, betaalprovider, licentie, fulfilment, verzending, kostprijs, vaste productie, mediakosten en verdeling. Splits bedragen per product bij verschillende grondslagen. Vraag bij ontbrekende verdeling wie de advertentiekosten draagt, over welke basis het percentage loopt en in welke volgorde kosten worden verrekend. Zet onbekend nooit op nul.

## Beslissen

1. Reken een voorzichtig basisscenario zonder optionele verkoop. Bereken daarna een realistische mix op basis van gemeten aantallen. Bij één kassakoopje is de verwachte bruto orderwaarde de hoofdprijs plus de meeneemkans maal de extra prijs. Houd een goedkopere, vervangende verkoop apart. Tel deze niet bij de hoofdorder op. Controleer bij abonnementen welk tijdvenster en welk incassorisico de afspraak dekt.
2. Gebruik voor doel-CPA de orderwaarde op dezelfde omzetbasis als de ROAS gedeeld door de doel-ROAS. Voor leadgeneratie is de grens per lead de doel-CPA maal de gerealiseerde kans op een betalende klant per lead. Beoordeel daarnaast leadkwaliteit en vertraging. Klikkosten alleen zijn geen businesscase.
3. Trek voor de bijdrage per order de werkelijke variabele kosten van netto-omzet af op dezelfde basis. Break-even CPA vóór vaste kosten is deze bijdrage. Trek voor het geplande volume ook vaste kosten per order af. Deel de voor ROAS gebruikte orderwaarde door die resterende bijdrage. Bij een bijdrage van nul of lager bestaat geen winstgevend positief mediabudget bij die aannames. Benoem expliciet als het gekozen doel verlies geeft.
4. Houd twee overzichten bij. Voor de campagne is het resultaat vóór verdeling de totale bijdrage minus vaste kosten en media. Voor de eigen vergoeding geldt de contractuele formule. Onderscheid vergoeding over omzet, deel van het resultaat na kosten, vaste fee, staffel en minimum. Reken de kosten één keer. Toon bij verlies wie dit draagt. Geef bij een ontbrekende afspraak wel de bekende kosten en scenario’s en laat de vergoeding open.
5. Maak een lage, basis- en hoge prognose. Tel gerealiseerd plus verwachte resterende omzet en uitgaven. Toon geplande versus werkelijke spend, einddatum, vaste lasten, terugbetalingen en eigen vergoeding per scenario. Een voorspelling is geen budgettoestemming.

## Rekenhulp

Sla alleen de beschikbare velden per scenario in een tijdelijk JSON-bestand op. Draai vanuit de skillmap `python scripts/reken.py invoer.json`. De invoer hieronder is fictief.

```json
{"orderwaarde":80,"doel_roas":4,"conversiekans":0.1,"bijdrage_per_order":36,"vaste_kosten":100,"orders":10,"kosten":200,"omzet":800,"saldo":125,"reserve":30,"waarschuwing_uren":48,"daguitgaven":[75,75,90]}
```

Dit geeft €20 doel-CPA, €2 doel-CPL, €60 resultaat na media, circa 40 uur tot een leeg saldo en €145 aanvullend tegoed voor de opgegeven periode inclusief reserve. Het programma berekent geen contractuele vergoeding of btw. Leid de bijdrage vooraf af. Gebruik orders, omzet, bijdrage en kosten uit dezelfde populatie en periode. Gebruik aparte bestanden voor gemeten en voorspelde resultaten. Als Python ontbreekt, volg de formules en controleer de uitkomst met een tweede berekening.

**Tegoed** Gebruik bij vooruitbetaling het actuele besteedbare saldo van het hele account. Tel alle campagnes mee die uit datzelfde tegoed putten, inclusief mogelijke verhogingen en relevante lasten. Houd een voorgestelde betaling voor één klant gescheiden van overige accountkosten. Bij automatische facturatie controleer je betaalstatus en geldende limieten. Een historisch bedrag, factureringsdrempel of dagbudget is geen saldo.

Elke waarde in daguitgaven staat voor de verwachte uitgaven van het hele account tijdens een volgend tijdvak van 24 uur, met gelijkmatige besteding binnen dat tijdvak. Onderscheid peiltijd en geplande start. Een concept verbruikt zelf niets. Gebruik start_over_uren voor de wachttijd vanaf de peiling, alleen als het hele account tot die start niets verbruikt. Anders reken je vanaf nu en neem je de bestaande campagnes mee. Bij onbekende start rapporteer je dekking vanaf een hypothetische start en geen actueel alarm. Modelleer afwijkende uren, een gedeeltelijke laatste dag en een korter venster handmatig op uurbasis. Gebruik het kleinste van de afgesproken dekkingsduur en de resterende looptijd, plus eventuele andere lopende verplichtingen. Vul bijstorting aan tot de benodigde kosten plus expliciete reserve minus werkelijk tegoed, minimaal nul. Benoem de horizon. Controleer op aangekondigde stortingen en meld tijdig als de betaaldoorlooptijd in gevaar komt. Laat nooit automatisch geld overmaken.
