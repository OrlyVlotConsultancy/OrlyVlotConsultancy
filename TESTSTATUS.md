# Teststatus

Dit is de lokaal gecontroleerde bouwversie van Maak een website. Het pakket bevat de skill, browserinstructies, bouw- en beheergidsen en een fictieve voorbeeldsite.

| Onderdeel | Status |
| --- | --- |
| Agent Skills en distributie | Frontmatter, mapstructuur, relatieve bestanden, browsertekst en beide ZIP’s lokaal gecontroleerd. De browsertekst is opnieuw gegenereerd uit de hoofdskill en referenties. |
| Voorbeeldsite | Uitgevoerd in Chromium op een lokale HTTPS-testserver. Homepage en privacypagina openen. Mobiele breedte, desktopweergave en toetsenbordstart gecontroleerd. Op beide pagina’s laadt het lokale Journey Consultancy-logo op 108 pixels breed en verwijst de footerlink naar journeyconsultancy.nl. |
| Toestemmingsmodule | Lokaal gecontroleerd: geen GTM-download bij een schoon bezoek, weigeren of preview. Na toestemming is één GTM-download aangevraagd en krijgt de datalaag één pageview en één contactklik zonder vrije queryparameters. Na intrekken stopt het laden bij heropenen en op een tweede open tabblad. De GTM-download werd onderschept door de test. |
| Publicatiecontrole voor de footer | Lokaal getest: ontbrekende logo’s en links worden hersteld, een gewijzigde link wordt afgekeurd en hersteld, en tekstmodus blijft behouden bij een volgende uitrol. De echte Cloudflare- en GitHub-releases zijn niet uitgevoerd. |
| Hostingroute en releasecontrole | De openbare releasecontrole is getest met gesimuleerde HTTP-antwoorden voor een aangegeven Cloudflare-project zonder GitHub en voor een bestaande host. Een verkeerde release, loginpagina, ontbrekende pagina of asset, onverwachte redirect, 401/403 en lokale of Codex-URL worden afgekeurd. Een echte Cloudflare-uitrol en praktijktests van de accountscenario’s staan open. |
| Opt-in | De renderer produceert lege openbare uitvoer bij concept, gereed en pauze. Een besloten preview heeft geen formulierbestemming. De livevorm vereist een matchend domein en complete overdracht. Een mobiele Chromium-proef met een nagebootste POST-bestemming bevestigde veldvalidatie en verzending van fictieve gegevens. |
| Nabouwcontrole | De vroegere proef van Vino Victoria wordt afgekeurd op Instagram-feed, reviews en de kaart. Een fictieve browserproef op 1440 en 390 pixels slaagt bij behoud van de functies. Dezelfde proef met een kaart die zonder akkoord is vervangen door een link faalt. |
| Sitemap | XML, paginalinks en `robots.txt` opgehaald via het lokale HTTPS-testadres. Het meegeleverde voorbeeld houdt indexering uit. |
| Codex | Codex detecteert de geïnstalleerde projectskill. Een eerdere volledige praktijktest werd geweigerd omdat het toegangstoken niet kon worden vernieuwd. |
| ChatGPT, Claude en Gemini | De startgids beschrijft deze routes en het pakket bevat de uitvoercheck voor professionele sessies en gratis accounts. Een praktijktest per app staat open. |
| Live hosting en accounts | Een klantaccount voor hosting, GA4/GTM, Google Search Console en Bing is nodig voor de praktijkproef met live deployment, werkelijke ontvangst van events en geverifieerde sitemapinzending. De huidige proef draait lokaal. |

Voor een commerciële uitgave staan de praktijkproeven, licentie, updatebelofte en ondersteuning nog open.
