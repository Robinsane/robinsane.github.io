# Wikker — websitevereisten

Status: requirements voor de eerste websiteversie. Dit document beschrijft de website; het is geen opdracht om de Wikker-dienst zelf te wijzigen.

## 1. Doel en doelgroep

Wikker.be wordt de Nederlandstalige introductie- en hulpwebsite van Wikker, gericht op Vlaamse KMO’s en VZW’s. De website vervangt de bestaande GitHub Pages-website en wordt opnieuw gratis via GitHub Pages gehost, op het eigen domein `wikker.be`.

Een bezoeker moet snel begrijpen wat Wikker doet, herkennen waarom het nuttig kan zijn en vervolgens naar **Aan de slag** gaan. Daar vraagt de bezoeker per e-mail een configuratie op maat aan en krijgt die begeleiding bij het aansluiten van de mailbox.

De website moet ook duidelijk en comfortabel zijn voor oudere bezoekers en mensen met beperkte technische ervaring.

## 2. Productverhaal en inhoudelijke uitgangspunten

### Kernboodschap

Wikker automatiseert de mailbox van uw KMO of VZW. Het analyseert inkomende e-mails en betrekt de juiste personen bij de opvolging.

Voorgestelde openingszin, nog redactioneel verfijnbaar:

> Belangrijke mails bij de juiste persoon.

Voorgestelde toelichting:

> Wikker analyseert uw inkomende e-mails en brengt de juiste personen op de hoogte, met een handige analyse erbij. Gratis en afgestemd op uw KMO of VZW.

### Drie voordelen

1. **De juiste persoon, meteen mee.** De verantwoordelijke personen krijgen de analyse in CC en kunnen de mail gericht opvolgen.
2. **Afgestemd op uw organisatie.** U beschrijft in uw eigen woorden welke soorten mails bij welke personen horen. Wikker wordt daarop ingesteld.
3. **Meer systeem in uw inbox.** Herkenbare voorvoegsels in de onderwerpregel helpen om hun opvolging snel te onderscheiden.

De analyse als voordeel hoort bij het bereiken van de juiste persoon; ze krijgt geen afzonderlijke uitgebreide verkoopsectie.

### Werking die de website correct moet weergeven

- De gebruiker laat een mailbox en een configuratie op maat registreren.
- Daarna stelt de gebruiker bij de eigen e-mailprovider een regel voor omleiding in.
- Wikker analyseert de tekst van de binnenkomende mail: afzender, belang, dringendheid, vermoedelijke spam/phishing en passende verantwoordelijken. De beoordeling is configureerbaar.
- Het resultaat gaat als antwoord terug naar de oorspronkelijke, aangesloten mailbox. De analyse staat bovenaan, met de oorspronkelijke mail en bijlagen erbij.
- De verantwoordelijke personen staan in CC. De oorspronkelijke externe afzender ontvangt de analyse niet.
- Per bericht kiest Wikker maximaal één routering. Een routering kan twee of meer e-mailadressen bevatten.
- In de huidige MVP zijn er maximaal negen routeringen per aangesloten mailbox. Dit is een huidige productgrens, geen blijvende belofte.
- De korte productuitleg bevat geen toevoeging zoals “of geen routering”. De FAQ mag wel uitleggen wat `[Todo]` betekent.
- De inhoud van bijlagen wordt niet geanalyseerd. Dit is een intern inhoudelijk uitgangspunt voor de websitebouwer; het krijgt in de eerste versie geen eigen publieke uitleg. Schrijf nergens dat bijlagen inhoudelijk worden geanalyseerd.
- Automatisering staat centraal in het verhaal. AI is een kernonderdeel van de dienst, maar hoeft niet de openingsboodschap te domineren.

### Gratis en verwerkingstijd

- Iedereen kan blijvend gratis mailboxen aansluiten op de service.
- Gratis gebruik moet duidelijk zichtbaar zijn op de homepage en op Aan de slag, ook al heet de hoofdknop uitsluitend **Aan de slag**.
- De verwerkingscapaciteit is beperkt; berichten worden via een wachtrij verwerkt.
- Bij drukte kan de verwerking langer duren. Er wordt geen concrete verwerkingstijd, onmiddellijke verwerking of beschikbaarheidsgarantie beloofd.
- Wikker doet zijn best om de verwerking gemiddeld zo snel mogelijk te laten verlopen.
- Mogelijk komen er later betalende opties voor een hogere verwerkingsprioriteit. Presenteer die niet als bestaand aanbod en maak hiervoor in de eerste versie geen prijspagina of betaalfunctionaliteit.
- Verzin geen gebruiksquota of andere beperkingen. De limiet van negen routeringen staat los van de verwerkingswachtrij.

## 3. Taal en redactie

- Alle eigen website-inhoud is volledig in het Nederlands, inclusief navigatie, metadata, foutmeldingen en toegankelijkheidslabels.
- Gebruik helder Nederlands voor Vlaanderen en consequent **u/uw**.
- Toon: warm, toegankelijk, licht formeel en rustig.
- Schrijf korte alinea’s met concrete koppen. Vermijd overdreven marketingtaal en technische uitleg op de homepage.
- Leg eerst uit dat bepaalde soorten mails naar bepaalde personen moeten; introduceer daarna eventueel het woord “routering”.
- Leg configuratie uit zoals aan een nieuwe administratieve medewerker: “Dit soort mails moet u naar deze personen doorsturen.”
- Behoud herkenbare benamingen uit e-mailprogramma’s waar nodig. Vermeld bijvoorbeeld “Regels (Rules)” en “Omleiden (Redirect)” wanneer dit helpt bij een anderstalige interface.
- Gebruik geen beloften over foutloze analyses, gegarandeerde phishingdetectie of gegarandeerde reactiesnelheid.
- Beschrijf `[Spam?]` en `[Phish?]` kort als vermoedens. Bouw hier geen lange waarschuwingssectie rond.
- Geen fictieve klanten, getuigenissen, aantallen, keurmerken of productresultaten.

## 4. Pagina’s en navigatie

| Pagina | Voorgesteld pad | Doel | Plaats in navigatie |
| --- | --- | --- | --- |
| Home | `/` | Begrijpen en interesse wekken | Via merknaam en hoofdmenu |
| Aan de slag | `/aan-de-slag/` | Configuratie aanvragen, aansluiten en testen | Prominent in hoofdmenu |
| Veelgestelde vragen | `/veelgestelde-vragen/` | Praktische vragen en problemen oplossen | Hoofdmenu |
| Privacy | `/privacy/` | Begrijpelijke uitleg over gegevensverwerking | Footer |
| Over ons | `/over-ons/` | Maker en motivatie leren kennen | Footer |
| Updates | `/updates/` | Geplande verbeteringen en uitgebrachte versies | Footer zodra er inhoud is |

Gebruik een kleine, consistente header en footer. De merknaam **Wikker** linkt naar de homepage. De belangrijkste route blijft Home → Aan de slag → configuratie aanvragen.

De footer bevat minimaal links naar Privacy, Over ons en hulp via `info@wikker.be`. Voeg Updates pas toe wanneer de pagina bruikbare inhoud bevat.

### 4.1 Home

Gewenste volgorde:

1. **Openingsblok:** korte titel, één korte uitleg, duidelijk “Gratis” en de hoofdknop **Aan de slag**.
2. **Drie voordelen:** compacte tekstblokken met de voordelen uit hoofdstuk 2.
3. **Zo werkt het:** drie eenvoudige stappen: beschrijf uw werking; laat uw configuratie instellen en sluit uw mailbox aan; ontvang analyses met de juiste personen in CC.
4. **Gratis toegelicht:** gratis mailboxen aansluiten, met een korte vermelding dat verwerking bij drukte langer kan duren.
5. **Afsluitende uitnodiging:** opnieuw **Aan de slag** en een rustige verwijzing naar de veelgestelde vragen.

Houd de pagina kort. Maak in de eerste versie geen nagebootste mailbox, screenshots, resultaatdemo, carrousel of uitgebreid productvoorbeeld. Een visuele demonstratie kan later worden toegevoegd.

### 4.2 Aan de slag

Gebruik een duidelijke, genummerde volgorde. Bezoekers moeten begrijpen dat de configuratie eerst bevestigd moet zijn voordat ze mails beginnen om te leiden.

#### Stap 1 — Beschrijf uw werking

Leg uit dat een vrije beschrijving volstaat. Vraag om:

- De organisatie en de mailbox die aangesloten moet worden.
- De soorten mails die binnenkomen.
- Wie welke mails moet krijgen, met de bijbehorende e-mailadressen.
- Eventuele aandachtspunten voor de analyse.

Vermeld het huidige maximum van negen routeringen per mailbox waar dit praktisch relevant is. Eén routering kan meerdere ontvangers hebben.

Hoofdactie: **Configuratie aanvragen**, gericht aan `config@wikker.be`.

#### Gedrag van de aanvraagknop

- De eerste versie gebruikt een `mailto:`-link met een Nederlandstalig onderwerp en een vooraf ingevulde, bewerkbare berichtstructuur.
- De knop opent een concept in het ingestelde mailprogramma. De bezoeker moet de mail zelf controleren en verzenden; er wordt niets automatisch verstuurd.
- Benoem dit bij de knop: “Opent uw mailprogramma. U vult uw uitleg aan en verzendt de mail zelf.”
- Toon `config@wikker.be` ook als leesbare tekst, zodat iemand zonder werkende mailkoppeling het adres kan overnemen.
- Houd onderwerp en berichtstructuur kort en codeer speciale tekens en regeleinden correct voor een `mailto:`-link.
- Gebruik duidelijke invulregels, geen vooraf ingevulde echte of fictieve ontvangers die iemand per ongeluk als configuratie kan opsturen.
- Toon naast de knop een kort voorbeeld in een rustige grijstint, met voldoende contrast. Bijvoorbeeld: “Mails over … moeten naar … . Let bij deze mails vooral op … .” Geen uitgewerkte facturatie- of verkoopdemo.
- Een voorbeeld in de tekst van een mailconcept kan niet betrouwbaar lichtgrijs worden vormgegeven. De grijze voorbeeldtekst staat daarom op de website; het mailconcept bevat gewone tekst.
- Geen invoerformulier of JavaScript nodig in de eerste versie. Een bewerkbaar veld op de website met verdwijnende voorbeeldtekst is alleen een mogelijke latere uitbreiding.

#### Stap 2 — Wacht op bevestiging

Wikker stelt de configuratie op maat in en bevestigt wanneer de mailbox klaar is. Geef geen verzonnen antwoordtermijn. Begin pas na bevestiging met omleiden.

#### Stap 3 — Stel uw mailboxregel in

Gebruik de technische bijlage in hoofdstuk 12 als bron voor de aansluitinstructies. Redigeer die naar begrijpelijke webinhoud. Technische details horen op deze hulppagina, niet in de openingsuitleg.

Minimaal opnemen:

- Outlook op het web en nieuw Outlook.
- Klassiek Outlook.
- Algemene aanwijzingen voor andere providers die automatische omleiding via regels ondersteunen. Presenteer die niet als afzonderlijk geteste integraties.
- Het verschil tussen omleiden en gewoon doorsturen: gebruik de omleidingsactie zoals in de handleiding, met behoud van de oorspronkelijke afzender.
- De eigen geregistreerde mailbox als eerste ontvanger en het bevestigde Wikker-adres als tweede ontvanger in dezelfde omleidingsactie.
- Het Wikker-ontvangstadres wordt door Wikker bevestigd. Een adres zelf samenstellen activeert geen mailbox.
- De vereiste uitzondering voor de afzender van Wikker-analyses om herhaalde verwerking te vermijden. Vul het daadwerkelijke afzenderadres pas in na bevestiging door de eigenaar.
- Oorspronkelijke mails behouden; geen verwijderactie aan de regel toevoegen.
- Mogelijke blokkering van externe omleiding door Microsoft 365 en het betrekken van de mailboxbeheerder.

De huidige handleiding bevat het patroon `wikker+mail=company.be@wikker.be`. Toon dit hoogstens als technische hulp bij het bevestigde adres, zonder een interactieve adresgenerator te bouwen.

Controleer providerspecifieke menu’s en officiële hulplinks bij implementatie. Gmail krijgt geen uitgebreide eigen installatiehandleiding zolang die niet is bevestigd.

#### Stap 4 — Test en start

- Begin met een onschadelijke testmail vanaf een ander account en beperk de regel eerst tot een herkenbaar testonderwerp.
- Controleer dat de oorspronkelijke mail behouden blijft.
- Controleer ontvangst van de analyse bovenaan het antwoord en de juiste personen in CC.
- Controleer dat de oorspronkelijke externe afzender geen analyse ontvangt.
- Controleer dat er geen herhalende omleidingslus ontstaat. Schakel bij een lus de regel uit en vraag hulp.
- Breid de regel pas uit na een geslaagde test.
- Beloof geen vaste groepering of volgorde in conversatieweergave; dit hangt van het mailprogramma af.

Onder de stappen staat een rustige hulpverwijzing naar `info@wikker.be`.

### 4.3 Veelgestelde vragen

Geef korte, directe antwoorden op minimaal deze vragen:

- Wat doet Wikker?
- Voor wie is Wikker bedoeld?
- Is Wikker echt gratis? Blijft mailboxen aansluiten gratis?
- Hoe vraag ik een configuratie aan?
- Wat moet ik vertellen over de soorten mails en verantwoordelijken?
- Hoeveel routeringen zijn mogelijk? Kunnen meerdere personen dezelfde mails ontvangen?
- Werkt het met mijn e-mailprovider?
- Heb ik hulp van mijn IT-beheerder nodig?
- Waar verschijnt de analyse en wie ontvangt die?
- Ontvangt de oorspronkelijke afzender de analyse? Antwoord: nee.
- Wat betekenen de onderwerpvoorvoegsels?
- Waarom duurt een analyse soms langer?
- Wat kan ik controleren als er geen analyse aankomt?
- Hoe laat ik mijn configuratie aanpassen? Via `config@wikker.be`.
- Hoe stop ik? Door mails niet langer naar Wikker om te leiden. De gebruiker houdt zelf de controle en kan dit op elk moment doen.
- Waar kan ik terecht met een vraag? `info@wikker.be`.

Betekenis van de voorvoegsels:

| Voorvoegsel | Betekenis |
| --- | --- |
| `[Wikt]` | Verantwoordelijke personen zijn in CC op de hoogte gebracht. |
| `[Todo]` | De mail moet nog worden doorgestuurd, verwerkt of verwijderd. |
| `[Spam?]` | Vermoedelijk spam. |
| `[Phish?]` | Vermoedelijk phishing. |

Leg kort uit dat de herkenbare onderwerpen helpen om eerst de overige mails af te handelen en vermoedelijke spam/phishing later te beoordelen. Presenteer een vermoeden niet als zekerheid.

Bij ontbrekende analyses: regel ingeschakeld, registratie bevestigd, exact ontvangstadres, ongewenste mail en eventuele blokkering van externe omleiding controleren. Bij verdere problemen: testonderwerp en ongeveer het verzendtijdstip doorgeven aan de ondersteuning.

### 4.4 Privacy

Schrijf een compacte, concrete uitleg in gewone taal, op basis van deze door de eigenaar opgegeven werking:

- De mailserver bevindt zich in Zwitserland.
- AI-verwerking gebeurt op eigen apparatuur thuis in België.
- Voor AI-verwerking worden geen externe AI-diensten gebruikt. Schrijf niet dat er helemaal geen externe infrastructuur wordt gebruikt: er is wel een mailserver in Zwitserland.
- Binnenkomende en uitgaande mails worden onmiddellijk na verwerking respectievelijk verzending verwijderd.
- De mailboxconfiguratie blijft opgeslagen om de dienst te laten werken, inclusief de benodigde instructies en adressen.
- Voor inzicht in wachtrijen en congestie worden ontvangst- en verwerkingstijden per mailbox geregistreerd.
- Beschrijf deze registratie niet als “we bewaren alleen e-mailadressen”.
- Vermijd absolute claims zoals “er wordt helemaal niets opgeslagen”, certificeringen en ongeverifieerde uitspraken over wettelijke conformiteit.

De bestaande technische handleiding noemt een controlemap voor niet-herkende of dubbelzinnige berichten. Volgens de recentere toelichting van de eigenaar worden zulke berichten naar de oorspronkelijke mailbox teruggestuurd en blijven ze daar beschikbaar. Neem de oude controlemapclaim niet over; verifieer de precieze afhandeling vóór publicatie van deze uitleg.

Een afzonderlijke aanvraagprocedure voor het verwijderen van configuraties wordt in deze eerste websiteversie niet uitgewerkt, op verzoek van de eigenaar. Dit is een afbakening van de website-inhoud en geen vaststelling over toepasselijke wettelijke verplichtingen.

### 4.5 Over ons

Een bescheiden, persoonlijke pagina die vertrouwen en sympathie opbouwt. Geen prominente makerssectie op de homepage nodig.

Beschikbare verhaalelementen:

- Wikker is een initiatief van Robin Boone.
- Robin werkt professioneel als senior IT engineer en geeft programmeerlessen.
- Het project ontstond mede vanuit de wens om leerlingen te tonen dat hun leerkracht ook zelf werkende toepassingen bouwt.
- Het is een klein initiatief: Robin verdient er momenteel niets aan en investeert er zelf geld in.
- De verwerking gebeurt op eigen apparatuur; een korte knipoog dat die apparatuur ook het huis verwarmt kan hier passen.
- Link naar [Robin Boone op LinkedIn](https://www.linkedin.com/in/robin-boone/), als gewone link zonder embed.

De eigenaar noemt een AI-achtergrond aan UGent. De exacte opleiding of kwalificatie is nog niet opgegeven; verzin geen diploma, certificering of academische titel. Laat deze vermelding weg totdat de formulering bevestigd is.

### 4.6 Updates

Een leuke, ondergeschikte aanvulling. Gebruik voorlopig één pagina met twee korte onderdelen:

1. **Gepland:** beknopte verbeteringen met een begrijpelijke status, bijvoorbeeld “In onderzoek” of “Gepland”. Geen leverdata beloven zonder bevestiging.
2. **Nieuw in Wikker:** uitgebrachte wijzigingen, nieuwste bovenaan, met datum, eventueel een bestaand versienummer en een korte uitleg van het voordeel voor gebruikers.

Maak duidelijk of een wijziging de Wikker-dienst of de website betreft. Verzin geen versienummers, uitgebrachte functies of roadmapitems. Publieke datums worden in het Nederlands getoond; bronbestanden mogen een eenduidig datumformaat gebruiken.

Splits pas op in een roadmap en een versiearchief als de hoeveelheid inhoud dat nuttig maakt. Bouw geen aparte detailpagina per kleine wijziging. Publiceer of link de pagina pas wanneer echte inhoud beschikbaar is.

## 5. Vormgeving en toegankelijkheid

- Minimalistisch, rustig en intuïtief; duidelijke hiërarchie en voldoende witruimte.
- Voorlopig volstaat de merknaam als tekstlogo. Geen logo-ontwerp of beeldgeneratie nodig.
- Nog geen definitief kleurenpalet. Definieer kleuren centraal met CSS-variabelen, zodat het palet eenvoudig kan wijzigen.
- Gebruik een lichte basis, goed leesbare tekst en een herkenbare accentkleur voor acties; dit is een voorlopige uitvoering, geen definitieve huisstijl.
- Systeemlettertypes, comfortabele regelafstand en een lopende tekstgrootte van circa 18 px als uitgangspunt.
- Beperk de leesbreedte, bijvoorbeeld tot ongeveer 65–75 tekens per regel voor langere teksten.
- Zorg dat kleine schermen, vergroting en lange e-mailadressen geen horizontale paginaoverflow veroorzaken.
- Duidelijke link- en knopteksten; geen afhankelijkheid van alleen kleur om betekenis over te brengen.
- Contrast als toetsbare eis: minimaal 4,5:1 voor gewone tekst en 3:1 voor grote tekst. Ook de grijze voorbeeldtekst blijft leesbaar.
- Volledige toetsenbordbediening met zichtbare focus, logische focusvolgorde en een link om rechtstreeks naar de inhoud te gaan.
- Semantische HTML, één duidelijke hoofdkop per pagina en een logische koppenstructuur.
- Geen hover-afhankelijke informatie, automatisch bewegende onderdelen, scrollanimaties, video’s of carrousels.
- Geen onnodig ingeklapt mobiel menu. Een eenvoudig menu dat over meerdere regels mag lopen heeft de voorkeur.
- FAQ-antwoorden mogen volledig zichtbaar zijn of native HTML `details`/`summary` gebruiken; daarvoor is geen JavaScript nodig.

## 6. Technische opzet en snelheid

- Volledig statische website, gratis te hosten via GitHub Pages op `wikker.be`.
- Alle pagina-inhoud wordt tijdens het bouwen naar HTML omgezet. Geen inhoud laden of renderen via JavaScript in de browser.
- Gebruik Markdown voor langere inhoud waar praktisch, met gedeelde eenvoudige layouts. Kies de lichtste onderhoudbare generator die daarvoor nodig is; er is nog geen verplicht framework.
- Markdown als bron mag de laadtijd van de gepubliceerde site niet beïnvloeden: bezoekers ontvangen vooraf gebouwde HTML.
- Eén klein gedeeld stylesheet; centraal beheer van kleuren en basisafmetingen.
- Geen JavaScript in de eerste versie, tenzij een later expliciet goedgekeurde functie het noodzakelijk maakt.
- Geen frontendframework, externe fonts, zware afbeeldingen, iconenbibliotheek of externe runtime-afhankelijkheden nodig.
- Gebruik gewone links voor navigatie en contact.
- Geen accounts, dashboard, backend, database, betaalmodule of formulierverwerkingsdienst voor de website.
- Geen analytics, tracking, cookies, externe embeds of cookievoorzieningen toevoegen in de eerste versie.
- Houd de initiële overdracht van HTML en CSS per pagina bij voorkeur onder 100 kB gecomprimeerd. Dit is een bouwdoel, geen marketingclaim.
- Deelbare header/footer en centraal beheerde contactgegevens voorkomen tegenstrijdigheden tussen pagina’s.
- Configureer het eigen domein, HTTPS en consistente interne paden voor GitHub Pages. Controleer bestaande DNS-instellingen vóór wijzigingen.
- Leg de lokale preview, build en publicatie beknopt vast in de implementatiedocumentatie.

## 7. Technische SEO

Geen uitgebreid zoekwoordenonderzoek in deze fase. De website krijgt wel een nette technische en inhoudelijke basis:

- Unieke Nederlandstalige paginatitels en metabeschrijvingen.
- Correcte taalinstelling, bij voorkeur `lang="nl-BE"`.
- Beschrijvende URL’s en crawlbare interne links.
- Betekenisvolle koppen en vanzelfsprekende termen zoals Wikker, mailboxautomatisering, KMO en VZW, zonder geforceerde herhaling.
- Canonieke URL’s op het definitieve domein en één gekozen URL-vorm.
- Een sitemap met gepubliceerde pagina’s en een passend `robots.txt`.
- Basismetadata voor gedeelde links; geen grote sociale afbeelding verplicht.
- Een Nederlandstalige 404-pagina met een link naar Home en Aan de slag.
- Geen verzonnen bedrijfsgegevens, beoordelingen of onjuiste structured data. Voeg gestructureerde gegevens alleen toe wanneer ze inhoudelijk kloppen en nuttig zijn.
- Controleer of bekende oude publieke URL’s een passende bestemming of verwijzing nodig hebben. Veronderstel geen serverredirects die GitHub Pages niet kan uitvoeren.

## 8. Buiten de eerste versie

- Logo en definitief kleurenpalet.
- Productdemo’s, screenshots en uitgebreide voorbeelden van routeringen.
- Online configuratie-editor, registratie of klantportaal.
- Automatisch mails verzenden vanuit de website.
- Betalingen en prioriteitsabonnementen.
- Analytics en tracking.
- Uitgebreid zoekwoordenonderzoek.
- Zoekfunctie, nieuwsbrief, reacties of blogfunctionaliteit.
- Meertaligheid.

## 9. Nog te bevestigen vóór relevante publicatie

Deze punten blokkeren het schrijven van de requirements niet. Gebruik geen verzonnen invulling tijdens de bouw:

- Het daadwerkelijke afzenderadres van Wikker-analyses voor de uitzondering in mailboxregels.
- De precieze afhandeling van niet-herkende of dubbelzinnige berichten, gezien het verschil tussen de bestaande handleiding en de nieuwere toelichting.
- De bewaartermijn van technische tijdregistraties en verificatie dat de privacytekst overeenkomt met de feitelijke werking.
- Eventuele exacte omschrijving van Robins AI-kwalificatie aan UGent, alleen als die wordt vermeld.
- Echte inhoud, versienummers en datums voor Updates. Bij ontbreken blijft deze pagina buiten de publieke navigatie.
- De te behouden oude URL’s en bestaande domein-/publicatieconfiguratie.
- Keuze van een kleine statische generator en publicatieworkflow bij implementatie.

## 10. Acceptatiecriteria

- Een nieuwe bezoeker kan na het openingsblok uitleggen voor wie Wikker bedoeld is, wat het doet en dat mailboxen aansluiten gratis is.
- De homepage blijft compact en leidt zichtbaar naar Aan de slag.
- De drie voordelen en de formulering over opvolging komen overeen met dit document.
- Alle eigen zichtbare teksten en metadata zijn Nederlands en gebruiken consequent u/uw.
- De aanvraagknop opent een correct geadresseerde conceptmail, verstuurt niets automatisch en toont daarnaast het contactadres.
- De startpagina laat bezoekers eerst configuratiebevestiging afwachten, daarna omleiding instellen en ten slotte testen.
- De aansluitinstructies maken het onderscheid tussen omleiden en doorsturen duidelijk en bevatten de controle op herhalende verwerking.
- De betekenissen van `[Wikt]`, `[Todo]`, `[Spam?]` en `[Phish?]` worden kort en correct uitgelegd.
- Er zijn geen vaste verwerkingssnelheden, ongeverifieerde privacyclaims of toekomstige functies als bestaande mogelijkheden gepresenteerd.
- De website werkt volledig met uitgeschakeld JavaScript en zonder externe fonts of trackingverzoeken.
- Mobiel gebruik, toetsenbordbediening, zichtbare focus, tekstvergroting en contrast zijn gecontroleerd.
- Alle interne links, contactlinks, gepubliceerde URL’s en de 404-pagina zijn gecontroleerd.
- Paginatitels, metabeschrijvingen, taalinstelling, canonieke URL’s en sitemap zijn aanwezig.
- HTTPS en het eigen domein werken na publicatie.
- Updates wordt alleen zichtbaar met echte inhoud; niet-bevestigde kwalificaties blijven weg.

## 11. Bronnen en voorrang

Deze requirements zijn gebaseerd op het gesprek met de eigenaar en op `customer_readme.md`. Recentere expliciete keuzes uit het gesprek hebben voor de website-inhoud voorrang. Technische verschillen die de juistheid van installatie- of privacy-instructies beïnvloeden moeten vóór publicatie worden gecontroleerd.

De relevante inhoud van het oorspronkelijke productdocument is opgenomen in hoofdstuk 12. Dit requirementsbestand is zelfstandig bruikbaar; het oorspronkelijke bestand is niet meer nodig als aanvullende bron. Het oorspronkelijke bestand is bij deze samenvoeging niet verwijderd.

## 12. Technische bijlage — mailbox aansluiten

Deze bijlage bewaart de installatie- en ondersteuningsinformatie uit de oorspronkelijke `customer_readme.md`. Ze is bronmateriaal voor de websitebouwer; niet elk technisch detail hoeft zichtbaar op de website te staan. Bij verschillen hebben de recentere productkeuzes in dit document voorrang. Providerspecifieke instructies en niet-bevestigde werking moeten vóór publicatie worden gecontroleerd.

### 12.1 Registratie en automatische verwerking

- Registreer het volledige mailboxadres en de configuratie met de adressen van de verantwoordelijke personen.
- Elke mailbox heeft een eigen registratie nodig, ook binnen hetzelfde organisatiedomein. `mail@company.be` en `support@company.be` zijn afzonderlijke mailboxconfiguraties.
- Alle opgeslagen configuraties worden automatisch verwerkt. Een configuratie-editor of account hoeft daarvoor niet open te blijven staan.
- Wacht op bevestiging dat het ontvangstadres geactiveerd is. Een correct gevormd adres alleen zorgt niet voor werkende ontvangst.

### 12.2 Ontvangstadres en herkenning van de mailbox

Het adrespatroon uit de oorspronkelijke handleiding: vervang de `@` in het volledige geregistreerde mailboxadres door `=`, plaats er `wikker+` voor en `@wikker.be` achter.

| Geregistreerde mailbox | Eerste ontvanger: eigen mailbox | Tweede ontvanger: Wikker |
| --- | --- | --- |
| `mail@company.be` | `mail@company.be` | `wikker+mail=company.be@wikker.be` |
| `support@company.be` | `support@company.be` | `wikker+support=company.be@wikker.be` |

Gebruik beide ontvangers in **dezelfde omleidingsactie**, met de eigen mailbox eerst. Gebruik altijd het door Wikker bevestigde ontvangstadres. Verwijder geen mailboxlabels zoals `+sales` uit het geregistreerde adres. Laat bij een uitzonderlijk lang mailboxadres eerst een ondersteunde bestemming bevestigen.

Technische achtergrond uit de oorspronkelijke handleiding: Wikker probeert de geregistreerde mailbox eerst te herkennen via omleidingsinformatie, zoals `Resent-From` en `Resent-Sender`, daarna via gebruikelijke doorstuurvelden van de provider. Als dat geen geregistreerde klant oplevert, dient het specifieke Wikker-bestemmingsadres als terugval. Dat adres blijft daarom belangrijk wanneer een provider omleidingsinformatie weglaat.

### 12.3 Outlook op het web en nieuw Outlook

De onderstaande Engelse menunamen komen uit de oorspronkelijke handleiding; controleer de actuele interface en geef op de website waar mogelijk Nederlandse benamingen met herkenbare alternatieven.

1. Open **Settings > Mail > Rules** en voeg een regel toe, bijvoorbeeld “Omleiden naar Wikker”.
2. Selecteer de berichten die geanalyseerd moeten worden, of kies **Apply to all messages**.
3. Kies **Redirect to** als actie. Voeg eerst het eigen geregistreerde mailboxadres toe en daarna het bevestigde Wikker-adres, in dezelfde ontvangerslijst.
4. Voeg een uitzondering toe voor berichten van het afzenderadres van Wikker-analyses. Wikker moet dit adres bevestigen.
5. Sla de regel op en schakel hem in. Voeg geen actie toe die de oorspronkelijke mail verwijdert of verplaatst.

Gebruik **Redirect to**, niet **Forward to** of **Forward as attachment**. Omleiden behoudt de oorspronkelijke afzender als zichtbare afzender.

Officiële referentielink uit de oorspronkelijke handleiding, bij implementatie op actualiteit te controleren: [Microsoft — automatisch doorsturen en omleiden met regels](https://support.microsoft.com/en-us/outlook/mail/use-rules-to-automatically-forward-messages).

### 12.4 Klassiek Outlook

1. Open **Rules > Manage Rules & Alerts > New Rule**.
2. Kies **Apply rule on messages I receive**.
3. Stel de gewenste voorwaarden in en kies **redirect it to people or public group**.
4. Voeg eerst het eigen geregistreerde mailboxadres en daarna het bevestigde Wikker-adres toe, in dezelfde ontvangerslijst.
5. Voeg de uitzondering voor het afzenderadres van Wikker-analyses toe.
6. Voltooi de regel en schakel hem in. Voeg geen verwijder- of verplaatsactie toe.

Als omleiden niet beschikbaar is, vraag de mailboxbeheerder om een omleiding aan de serverkant die de oorspronkelijke afzender behoudt. Vervang dit niet zonder overleg met Wikker door gewoon doorsturen.

### 12.5 Microsoft 365 en beheerderstoestemming

Een organisatie kan automatische verzending naar externe domeinen blokkeren. Vraag bij problemen de Microsoft 365-beheerder om de vereiste externe omleiding voor de specifieke mailbox en bestemming toe te staan. De foutcode `5.7.520` kan op een blokkering van extern doorsturen wijzen.

Officiële referentielink uit de oorspronkelijke handleiding, bij implementatie op actualiteit te controleren: [Microsoft — instellingen voor automatisch extern doorsturen](https://learn.microsoft.com/en-us/defender-office-365/outbound-spam-policies-external-email-forwarding).

### 12.6 Uitgebreide test en probleemonderzoek

Voer de test uit hoofdstuk 4.2 uit. Controleer daarnaast dat Wikker de omgeleide kopie met de oorspronkelijke afzender ontvangt en dat uitsluitend de ingestelde verantwoordelijke personen in CC staan.

Wikker voegt volgens de oorspronkelijke handleiding antwoordverwijzingen toe om conversatiegroepering te ondersteunen. Groepering en volgorde hangen af van het mailprogramma; onderwerpvoorvoegsels kunnen dit beïnvloeden. Beloof geen vaste presentatie.

Controleer zowel de naar de eigen mailbox omgeleide kopie als het Wikker-resultaat op herhaalde verwerking. Schakel bij een lus de regel uit en laat de mailboxbeheerder de regel aanpassen voordat die breder wordt ingeschakeld.

Bij providerspecifieke problemen kan ondersteuning de berichtbron of een `.eml`-kopie van de testmail nodig hebben. Een screenshot bevat niet de volledige bezorgingsheaders. Vermeld deze mogelijkheid alleen waar nodig bij probleemonderzoek, niet als standaardvereiste voor aanmelden.

### 12.7 Aanvullende resultaatinformatie

- `[Wikt]` betekent technisch dat één of meer verantwoordelijke personen in CC zijn opgenomen.
- `[Todo]` betekent technisch dat geen verantwoordelijke persoon in CC is opgenomen. Gebruik voor bezoekers de praktische uitleg uit hoofdstuk 4.3.
- `[Phish?]` en `[Spam?]` worden volgens de oorspronkelijke handleiding na de status toegevoegd. Een vermoeden verhindert de routering naar verantwoordelijken niet.
- Antwoorden op de analyse zijn volgens de oorspronkelijke handleiding gericht aan de geregistreerde mailbox.

### 12.8 Verschil met de oorspronkelijke handleiding

De oorspronkelijke handleiding beschreef dat berichten die geen geregistreerde klant identificeren, of meerdere klanten met dezelfde prioriteit identificeren, zonder analyse in een controlemap worden bewaard. De eigenaar heeft later aangegeven dat zulke berichten naar de oorspronkelijke mailbox teruggaan. Bewaar dit verschil als verificatiepunt; presenteer de oude controlemapwerking niet als actuele productbelofte en verzin geen afhandeling voor gevallen waarin de oorspronkelijke mailbox niet kan worden vastgesteld.
