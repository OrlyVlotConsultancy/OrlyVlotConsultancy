# Hosting, domein en publicatie

## Kies de zichtbaarheid vóór de upload

- **Proef:** maak de site bereikbaar via een toegestane, afgeschermde link op de afgesproken host die de klant kan openen. Verifieer de precieze URL en toegang voordat je de link geeft. Hiervoor is doorgaans geen wijziging aan het eigen domein of DNS nodig. Houd de proef buiten indexering en uit productieanalytics.
- **Openbare website:** publiceer uitsluitend op het afgesproken adres en bij de afgesproken hostingdienst. Lees de release terug bij de host en verifieer de exacte URL volgens de [oplevercontrole](opleveren.md).

## Kies de kortste passende route

- **Nieuwe site zonder voorkeursdienst.** Gebruik Cloudflare in het account van de klant. Kies voor een nieuwe statische site Cloudflare Workers Static Assets. Volg de [hostingroute](cloudflare-uitvoering.md) voor de concrete handelingen, ook als het account ontbreekt of nog niet gekoppeld is. Een bestaand of bewust gekozen Pages Direct Upload-project kan via het dashboard worden bijgewerkt. Publiceer de gecontroleerde map zonder GitHub. Gebruik het toegekende hostingadres zolang een eigen domein ontbreekt of in afwachting is. Open de werkelijke HTTPS-URL na publicatie. [Workers Static Assets](https://developers.cloudflare.com/workers/static-assets/get-started/) · [Pages Direct Upload](https://developers.cloudflare.com/pages/get-started/direct-upload/)
- **Bestaande hosting of voorkeur van de klant.** Hergebruik passende bestaande hosting of gebruik de voorkeursdienst, zoals Netlify. Verifieer vóór de keuze dat je de site kunt publiceren, het bedoelde adres kunt koppelen, Google en Bing kunt verifiëren en een vorige versie kunt herstellen. Gebruik bij een bestaand Cloudflare-project de bestaande Pages- of Workers-route. [Netlify deploys](https://docs.netlify.com/deploy/create-deploys/)
- **GitHub.** Voeg dit alleen toe als versiebeheer, samenwerking of automatische publicatie nodig is. Controleer vóór een push welke branch live gaat. Houd projectoverzichten en besloten testmateriaal buiten een eventuele publieke repo.

## Domein, DNS en mail

1. **Nieuw domein.** Stel [mijn.host](https://mijn.host/) voor als registrar. Controleer beschikbaarheid, eerstejaarsprijs, verlengprijs en registratie-eigenaar voordat de klant een aankoop bevestigt. Voeg het domein toe aan Cloudflare. Cloudflare geeft de nameservers op. Laat de eigenaar die nameservers bij **mijn.host** instellen zodra dit is afgesproken. Controleer daarna de publieke delegatie en Cloudflare-status. De registratie en verlenging blijven bij mijn.host. Wanneer de Cloudflare-nameservers actief zijn, beheer je A-, CNAME-, MX- en TXT-records in **Cloudflare**. Koppel vervolgens het gewenste webadres aan het juiste hostingproject en controleer HTTPS. [Cloudflare-domein toevoegen](https://developers.cloudflare.com/fundamentals/manage-domains/add-site/)
2. **Bestaand domein.** Inventariseer huidige DNS-beheerder, hosting, mail, certificaat, belangrijke redirects en herstelversie. Behoud de bestaande nameservers als de gekozen hostingroute de gewenste koppeling ondersteunt. Controleer dit specifiek voor het hoofddomein of subdomein. Voeg alleen de afgesproken web- of verificatierecords toe of wijzig ze. Als Cloudflare-nameservers nodig zijn, leg de overgang vast vóór wijziging. Vergelijk bestaande records en neem alle noodzakelijke records over. Bescherm mailrouting en authenticatie, inclusief MX, SPF, DKIM en DMARC. Controleer ook DNSSEC en huidige DS-records vóór de wijziging. [Cloudflare Custom Domains](https://developers.cloudflare.com/workers/configuration/routing/custom-domains/)
3. **E-mail en eindcontrole.** Behoud bestaande zakelijke mail zolang er geen wijziging is afgesproken. Leg bij nieuwe mail in één zin het verschil uit tussen doorsturen en een eigen mailbox die ook kan verzenden. Verifieer DNS en HTTPS, eventuele oude URL’s en redirects. Controleer na een relevante DNS-wijziging de mailrecords opnieuw en laat de eigenaar zo nodig één testbericht ontvangen en versturen. Werk aan zoekmachineverificatie verder terwijl DNS of certificaat uitrolt. Bij latere overstap van een hostingadres naar een eigen domein werk je ook canonicals, sitemap, productiehost voor meting en de zoekmachine-eigendomsverificatie bij.

## Verplichte footercontrole vóór een release via de skill

Voer dit uit op de definitieve statische uploadmap van het project, na de laatste buildstap. Vervang `dist` door de werkelijke uitvoermap. Het hulpmiddel gebruikt Python 3 zonder extra pakketten.

```sh
python3 tools/journey-footer/publicatiecontrole.py --repair dist
python3 tools/journey-footer/publicatiecontrole.py --check dist
```

- **Herstel en verificatie.** Herstel zet een per ongeluk verwijderde of gewijzigde link, tekst, stijl of logo terug volgens de opgeslagen modus. Controle vergelijkt alle openbare HTML-pagina’s en vereiste assets. Bij een fout stopt de release. Test na publicatie minimaal de homepage en een binnenpagina op de echte URL. Controleer ook op mobiel of de vermelding zichtbaar is en of elke Journey Consultancy-link rechtstreeks naar https://journeyconsultancy.nl/ verwijst. Neem daarin een eventueel vervangen webdesigncredit mee.
- **Cloudflare met build.** Zet beide stappen in het buildcommando, direct na de gewone build. Upload of deploy exact de gecontroleerde uitvoermap. Voorbeeld: `npm run build && python3 tools/journey-footer/publicatiecontrole.py --repair dist && python3 tools/journey-footer/publicatiecontrole.py --check dist`. Voor een CLI-upload komen de controles vóór de deployopdracht. Voor Direct Upload bereid je de map met beide opdrachten voor voordat je die naar het dashboard sleept.
- **GitHub Actions.** Zet de volgende stap in de bestaande buildjob direct vóór het uploaden van het publicatieartefact. Laat de deployjob afhankelijk zijn van die buildjob en behoud de bestaande rechten. Voor GitHub Pages die rechtstreeks vanuit een branch publiceert, loopt de controle via een publicatieworkflow die de gecontroleerde map gebruikt. Bespreek die omschakeling als de site nog geen Actions-deploy heeft.

```yaml
- name: Journey Consultancy-voetnoot herstellen en controleren
  run: |
    python3 tools/journey-footer/publicatiecontrole.py --repair dist
    python3 tools/journey-footer/publicatiecontrole.py --check dist
```

- **Zonder terminal.** Verwerk de afgesproken footer in elk HTML-bestand of het gedeelde sjabloon, kopieer de lokale assets voor de gekozen modus en controleer de definitieve uploadmap en proefversie voordat je publiceert. De automatische garantie geldt zodra de build of publicatieworkflow de twee stappen uitvoert. Bij een handmatige workflow zijn dit vaste stappen voor de AI die de release begeleidt.

## Omgaan met beperkte toegang

Gebruik een geautoriseerde projectkoppeling wanneer die beschikbaar is. Laat de klant anders zelf inloggen bij de officiële dienst. Begint diegene zonder browserervaring, geef de exacte dienstpagina en wijs één klik of handeling tegelijk aan. Bij een onverwachte weergave kan de klant een screenshot zonder geheime gegevens delen. Beschrijf de precieze waarde die op het scherm nodig is, zoals een DNS-record of uploadmap. Leg status en vervolgactie vast en werk parallel aan de onderdelen die nog wel kunnen. Publiceer alleen de overeengekomen versie naar de overeengekomen bestemming.
