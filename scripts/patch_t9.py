from pathlib import Path

p = Path("MikaT9/app/src/main/java/de/mika/t9/MikaT9Service.kt")
s = p.read_text()

common_words = """
hallo hallo hallo ich du er sie es wir ihr Sie mich dich sich uns euch mein meine meiner meinem deinen deine seiner ihrer unser eure
der die das den dem des ein eine einer einem einen eines kein keine keiner keinem keinen
und oder aber denn weil dass wenn als wie was wer wem wen wo wohin woher wann warum
ja nein doch nicht nie immer oft manchmal heute gestern morgen abend nachts jetzt gleich später bald
sein bin bist ist sind seid war waren wäre wären gewesen haben habe hast hat habt hatte hatten hätte
werden werde wirst wird werdet wurde wurden würde würden können kann kannst könnt konnte konnten könnte
müssen muss musst müsst musste mussten müssen dürfen darf darfst dürft durfte durften sollen soll sollst sollt
wollen will willst wollt wollte wollten mögen mag magst mögt möchte möchten
machen mache machst macht machen gemacht gehen gehe gehst geht gehen ging gegangen kommen komme kommst kommt
fahren fahre fährst fährt fahren ging gehen laufen laufe läufst läuft bleiben bleibe bleibst bleibt
geben gebe gibst gibt nehmen nehme nimmst nimmt bringen bringe bringst bringt holen hole holst holt
sagen sage sagst sagt sprechen spreche sprichst spricht reden rede redest redet fragen frage fragst fragt
antwort antworten antwortet schreiben schreibe schreibst schreibt lesen lese liest lest hören höre hörst hört
sehen sehe siehst sieht schauen schaue schaust schaut finden finde findest findet denken denke denkst denkt
wissen weiß weißt wissen kennen kenne kennst kennt verstehen verstehe verstehst versteht lernen lerne lernst lernt
arbeiten arbeite arbeitest arbeitet brauchen brauche brauchst braucht suchen suche suchst sucht warten warte wartest wartet
helfen helfe hilfst hilft fühlen fühle fühlst fühlt lieben liebe liebst liebt freuen freue freust freut
danke bitte hallo tschüss guten gut gute guter gutes schön schönste super prima toll okay klar genau richtig
heute morgen gestern tag tage woche wochen monat monate jahr jahre zeit uhr minute stunde
haus zuhause wohnung zimmer tür fenster küche bad schlafzimmer wohnzimmer balkon garten
frau mann kind kinder freund freunde freundin familie mutter mama vater papa eltern bruder schwester
essen trinken wasser kaffee tee milch brot brötchen butter käse wurst apfel banane obst gemüse
auto bahn zug bus bahnhof ticket fahrkarte fahren reisen weg straße stadt ort hier dort
telefon handy handy nummer anruf nachricht nachrichten email internet computer bildschirm tastatur
problem hilfe frage antwort idee plan termin treffen besuch arbeit pause feier geburtstag
gesund krank schmerz müde wach schlafen aufstehen sitzen stehen liegen gehen kommen bleiben
groß klein lang kurz hoch niedrig alt jung neu schnell langsam leicht schwer warm kalt heiß kühl
rot blau grün gelb weiß schwarz grau braun bunt schön hässlich sauber dreckig voll leer
viel viele paar Paare paare Paar mehr weniger genug wenig alle alles etwas nichts jemand niemand jeder jede jedes
erst zuerst dann danach vorher später zuletzt wieder noch schon gerade geradeaus vielleicht bestimmt
links rechts oben unten vorne hinten innen außen neben zwischen über unter vor hinter
ichs du es mir dir ihm ihr ihnen uns euch mein dein sein ihr unser euer
Montag Dienstag Mittwoch Donnerstag Freitag Samstag Sonntag Januar Februar März April Mai Juni Juli August September Oktober November Dezember
Peter Mika Michaela Mama Papa Schatz Liebling Danke Bitte Euskirchen Oeskerche
auf an aus bei mit nach von zu zum zur im ins am ans beim vom fürs über unter vor hinter
bitte danke entschuldigung sorry gern gerne vielleicht hoffentlich natürlich wirklich bestimmt
fertig klappt funktioniert funktioniert nicht geht gehts geht es stimmt passt fehlt kommt schon

Alaaf Oeskerche Oeskerchelaaf Fastelovend Fasteloven Fastelovends Karneval Karnevalszug Zoch Dreigestirn Prinz Bauer Jungfrau Jeck Jecke Jecken Narren Narrenzunft Sitzung Kostüm Kamelle Strüßjer Bützje Bützche Fööss Pänz Panz kölsch Kölsche Kölscher Kölsches Kölscheland Köbes Halve Hahn Himmel un Ääd Ääd Äädäppel Äädäppelschloot Ävver wat wells de maache wat fott es es fott et kütt wie et kütt Et hätt noch immer jot jejange Jode Dach Jode Morje Jode Ovend Do bes jeck Dat es prima Isch han dich jään mer losse de Dom in Kölle Kölle Alaaf Oeskerche Alaaf Öööös Kirche Alaaf Mädche Jung Kall Tünnes Schäl Trömmelche Veedel Hätz Hätzje Fründe Fründin Fründschaft Minsch Lück Jlöck Jlöckwunsch schönste herrlich fiere fiere feiern schun widder wat wor dat schön loss mer fiere loss jonn mer jonn janz joot joot jootes jooten
 
abholen abholen abholt abholte abholten abgerufen abgeben abgemacht abgeholt ablegen abmachen anmelden anmelden angemeldet anbieten anbietet anbieten anbieten anfangen anfange fängst fängt anfing angefangen ankommen ankomme ankommst ankommt anrufen anrufe anrufst anruft antworten antwortete antworteten aufbauen aufbauen aufbauen aufhören aufhöre aufhörst aufhört aufmachen aufmache aufmachst aufmacht aufpassen aufpasse aufpasst aufräumen aufräume aufräumst aufräumt aufstehen aufstehe aufstehst aufsteht ausfüllen ausfülle ausfüllst ausfüllt ausgeben ausgehen ausgehe ausgehst ausgeht ausmachen ausmache ausmachst ausmacht ausruhen ausruhe ausruhst ausruht aussehen aussehe aussiehst aussieht aussteigen aussteige aussteigst aussteigt ausziehen ausziehe ausziehst auszieht backen backe bäckst backt baden bade badest badet beginnen beginne beginnst beginnt bekam bekommen bekomme bekommst bekommt begleitet begleite begleitest begleitet benutzen benutze benutzt benutzt besuchen besuche besuchst besucht bestellen bestelle bestellst bestellt bezahlen bezahle bezahlst bezahlt bieten biete bietest bietet bitten bitte bittest bittet bleiben blieb bleibt blieben brauche brauchen braucht bringen brachte brachten buchst buche buchen bucht denken dachte dachten darf dürfen dürfte dürften einladen einlade einlädst einlädt einkaufen kaufe kaufst kauft einkaufen einkaufen einpacken einpacke einpackst einpackt einschlafen einschlafe einschläfst einschläft einschalten einschalte einschaltest einschaltet einsteigen einsteige einsteigst einsteigt eintragen eintrage einträgst einträgt empfehlen empfehle empfiehlst empfiehlt entscheiden entscheide entscheidest entscheidet entschuldigen entschuldige entschuldigst entschuldigt erklären erkläre erklärst erklärt erlauben erlaube erlaubst erlaubt erzählen erzähle erzählst erzählt essen esse isst esst fahren fahre fährst fährt fiel fielen finden fand fanden fliegen fliege fliegst fliegt fragen fragte fragten freuen freute freuten fühlen fühlte fühlten geben gab gaben gefallen gefalle gefällst gefällt gehen ging gingen genießen genieße genießt genoss gewinnen gewinne gewinnst gewinnt glauben glaube glaubst glaubt gratulieren gratuliere gratulierst gratuliert grüßen grüße grüßt halten halte hältst hält helfen half halfen holte holten hören hörte hörten kaufen kaufte kauften kennen kannte kannten klappen klappte klappten klingeln klingle klingelst klingelt kochen koche kochst kocht kommen kam kamen können konnte konnten kosten koste kostet lachen lache lachst lacht lassen lasse lässt lasst laufen lief liefen leben lebe lebst lebt legen lege legst legt lernen lernte lernten lesen las lasen liegt liegen liebe liebte liebten liefern liefere lieferst liefert machen machte machten meinen meine meinst meint merken merke merkst merkt mitbringen mitbringe mitbringst mitbringt mitkommen mitkomme mitkommst mitkommt mitnehmen mitnehme mitnimmst mitnimmt müssen musste mussten nehmen nahm nahmen nennen nenne nennst nennt öffnen öffne öffnest öffnet packen packe packst packt passen passe passt passierte passieren passiert planen plane planst plant probieren probiere probierst probiert putzen putze putzt putzte putzten reden redete redeten regnen regnet regnete reisen reise reist reist rennen renne rennst rennt reparieren repariere reparierst repariert rufen rufe rufst ruft sagen sagte sagten sammeln sammle sammelst sammelt schaffen schaffe schaffst schafft schlafen schlafe schläfst schläft schließen schließe schließt schloss schmecken schmecke schmeckst schmeckt schneiden schneide schneidest schneidet schreiben schrieb schrieben schwimmen schwimme schwimmst schwimmt sehen sah sahen setzen setze setzt setzen sitzen saß saßen sollen sollte sollten spielen spiele spielst spielt sprechen sprach sprachen springen springe springst springt starten starte startest startet steigen steige steigst steigt stellen stelle stellst stellt suchen suchte suchten tanzen tanze tanzt telefonieren telefoniere telefonierst telefoniert tragen trage trägst trägt treffen traf trafen trinke trinkst trinkt trinken trug trugen tun tue tust tut überweisen überweise überweist umsteigen umsteige umsteigst umsteigt umziehen umziehe umziehst umzieht unterschreiben unterschreibe unterschreibst unterschreibt vergessen vergesse vergisst vergesst verlieren verliere verlierst verliert verstehen verstand verstanden versuchen versuche versuchst versucht vorbereiten vorbereite vorbereitest vorbereitet vorstellen vorstelle vorstellst vorstellt warten wartete warteten waschen wasche wäschst wäscht wechseln wechsle wechselst wechselt wecken wecke weckst weckt werden wurde wurden werfen werfe wirfst wirft wiederholen wiederhole wiederholst wiederholt wünschen wünsche wünschst wünscht zahlen zahle zahlst zahlt zeigen zeige zeigst zeigt ziehen ziehe ziehst zieht zuhören höre zu hörst zu hört zu zurückkommen zurückkomme zurückkommst zurückkommt zurückrufen zurückrufe zurückrufst zurückruft zusagen zusage zusagst zusagt zusammenarbeiten zusammenarbeiten

abend abende abendessen abenteuer adresse akku alarm alltag anfang angebot ankunft anlage anmeldung anruf anrufe antwort antrag anzug apotheke app arbeit arbeitsamt arbeitsplatz arm arzt ärztin aufgabe aufenthalt aufnahme auftrag auge augen ausflug ausgang auskunft ausland ausnahme ausstellung auto autobahn autofahrer autofahrt automat bahnsteig balkon bank bar bauch baum becher bedarf bedienung bedingung bedeutung beine beispiel bekanntschaft bereich bericht beruf berufe bescheid beschwerde besuch bett bewohner bezahlung bild bilder bildschirm birne bitte blatt blumen bluse boden boten brief brille brot bücher buch büro busch butter café chance chef chefin computer datei datum decke dienst dienstag ding dinge dokument dorf dose drucker druckerei dusche ecke ehe eimer einladung einkauf einkäufe eintritt einzelzimmer eltern ende energie entspannung entscheidung entwickler erde ereignis erinnerung erklärung erlebnis essen fahrt fahrer fahrkarte fahrplan fahrrad familie farbe fehler feier feiertag fenster fernbedienung fernsehen fernseher fertigstellung fest festnetz feuer feuerwehr finger firma flasche fleisch flug flughafen flugzeug folge foto fotos frage fragen freizeit freund freundin freundschaft frühstück fuß füße fußball gabel galerie garage garderobe gast gaststätte gebäude geburt geburtstag gedanke gedanken gedicht gefühl geld geldautomat geldbörse geldbeutel gelegenheit gemeinde gemeinschaft gemüse gerät geräusch geschäft geschichte geschirr geschmack geschenk geschenke gesicht gesundheit getränk getränke gewitter gewicht gewohnheit glas glück glückwunsch gold gruppe grund grundstück haar haare hafen haltestelle hand handarbeit handbuch handschuh handy handwerker haus haushalt hausmeister haut heft heizung hilfe himmel hinweis hobby hochzeit hof holz hotel hund hunger husten idee information informationen inhalt insel installation internet jacke jahr jahreszeit job joghurt jugend jugendliche kabel kaffee kalender kamera kanne karte karten kasse kassenbon katze kauf kaufhaus käufer kellner kellnerin keller kenntnis kennzeichen kette kind kindergarten kino kissen klasse kleid kleidung kleider kleingeld klima klingel knopf koch kochbuch kochplatte kopf kopfhörer körper kosten krankheit kreuzung kredit kreis krimi kühlfach kühlschrank kunde kundin kunst kurs kurzurlaub laden lampe land landkarte landstraße laptop lautsprecher lebensmittel lebenslauf leiter leitung licht lieferung liste lohn lösung luft lunge lust mädchen magen mahlzeit mahlzeiten mappe markt maschine maßnahme material maus medikament medizin meinung menge menschen menschheit messer miete mietvertrag mieterin mieter mietwohnung milch million minute minuten mitarbeiter mitarbeiterin mitte möbel mode modell morgen mantel motor müll mülltonne museum musik nachbar nachbarin nachbarschaft nachmittag nachname nacht nachricht nachrichten nähe nährung name namensschild nase natur nebenjob nebenstraße neffe nerv netz netzteil neuigkeit nichtigkeit nummer oberfläche oberteil obst oktober öffnung ofen oma opa ordner organisation original ort outfit paket papier papierkorb park parkplatz partner partnerin party pass passwort patient pause pc pdf person personen pfanne pfarrer pferd pflanze pflanzen pflege pfleger pflegerin pflicht plan pläne platz polizei post postamt postbote postfach postkarte postleitzahl preis preise presse problem produkte produkt programm projekt prospekt prüfung pullover punkt punkte qualität quark quelle rad radio rand rat rate rathaus raum rechnung rechnungen recht rechtsanwalt rechtsanwältin regel regen regenschirm region reha reifen reihe reise reisepass reisezeit reisetasche restaurant rezept richtung ring rock rolle rollator rollstuhl rückfahrt rückmeldung rucksack runde sache sachen saft salat salz samstag sammlung schalter schatten schatz schere schicht schiff schild schlüssel schluss schmerz schmerzen schnee schneider schokolade schrank schraube schuh schuhe schule schüler schülerin schulter schutz schwester schwiegermutter schwiegervater see seife seite sekunde sekunden senat senator senatoren service sicherheit sieb sieben siegel silber situation sommer sonne sonntag sonnabend sonnenbrille sonntagabend sorte spaziergang spaß spiegel spiel spiele spielplatz sport sprache sprechstunde stadt stadtplan stand standort start startseite station status staubsauger steckdose stecker stelle stellplatz stempel sterne steuer steuerberater steuerberaterin stift stimme straßenbahn strom stromausfall stuhl stunde stunden suchmaschine süßigkeit süßigkeiten tablet tablette tag tageskarte tasche tasse tastatur taxi team technik telefon telefonat telefonnummer teller temperatur termine termin terminkalender terrasse text texte theater teil teilnahme teller terrasse test toilette topf tor tour tourist tourismus tradition training treppe treppenhaus treue trinkgeld trinken tür türgriff uhr uhren umfrage umgebung umleitung umzug unfall unterkunft unterlage unterlagen unternehmen unternehmer unternehmerin urlaub urkunde vater veranstaltung veranstaltungen verein vereine verkehr verkehrsmittel verkauf verkäufer verkäuferin vertrag vertrauen verwaltung video videos vieh vielleicht viertel vierteljahr vogel volk vollmacht vorabend vorfahrt vorhang vorname vorschlag vorschläge vorsicht vorstellung vortrag wahl wahlen währung wald wand wandern wanderung waren warenkorb wasser wasserflasche wasserhahn wechsel wechselgeld weg wege weihnachten weihnachtsbaum weihnachtsfeier weihnachtsgeschenk weihnachtsmarkt wein welt werk werkstatt wert wetter wetterbericht wettervorhersage wichtigkeit widerstand wind winter wohnort wohnung wohnzimmer wort wörter wortschatz wörterbuch wunsch wunde zahl zahlen zahlung zahlungen zeichen zeitung zeitschrift zettel ziel zimmer zitrone zug zugfahrt zugticket zugverbindung zusammenarbeit zusatz zustand zustellung zutritt

acht achtzehn achtzig elf eins einundzwanzig einunddreißig fünf fünfzehn fünfzig vier vierzehn vierzig neun neunzehn neunzig null sieben siebzehn siebzig sechs sechzehn sechzig drei dreizehn dreißig zehn zwölf zwanzig zwei hundert tausend million

abends abendsüber anfangs anfangszeit anschließend ansonsten bald beinahe besonders bisher dabei dadurch dafür dagegen daher damals danach daneben daran darauf daraus darum darunter darüber dazu ebenso endlich ebenfalls eventuell fast früher gegenüber heutzutage inzwischen jedenfalls kaum leider meistens mindestens mittlerweile möglicherweise natürlich niemals nochmals normalerweise offenbar plötzlich schließlich sofort später trotzdem ungefähr unterwegs vorerst vorher weiterhin wenigstens wieder zurück zusammen zusätzlich zuletzt zugleich zwischendurch

kölsche kölscher kölsch kölscheste kölschesten kölschisch kölsches kölscheland kölschejung kölschem kölschen kölschje kölschje Alaaf Oeskerche Euskirchener Euskirchen Euskirchenerin Oeskercher Oeskerche Alaaf Öööös Kirche Alaaf Narrenzunft Narrenzunftler Narrenzunftlerin Senator Senatssitzung Senatsabend Senatsorden Standquartier Standquartiereröffnung Karnevalssitzung Karnevalskostüm Karnevalsumzug Rosenmontag Weiberfastnacht Fastelovend Fastelovendszug Prinzenpaar Prinzengarde Tanzgarde Gardetanz Funkemariechen Mariechen Tanzmariechen Elferrat Sitzungssäle Sitzungskarte Eintrittskarte Kamelle Strüßjer Bützje Bützche Fasteleer Jeck Jecke Jecken Narren Narr Narrin närrisch närrische närrischer närrisches Zoch Zöch Trömmelche Fööss Pänz Hätz Hätzje Fründe Fründin Fründschaft Minsch Lück Jlöck Jlöckwunsch joot jootes jooten janz joot janz schön wat wor dat schön loss mer fiere loss jonn mer jonn et kütt wie et kütt wat fott es es fott et hätt noch immer jot jejange isch han dich jään do bes jeck dat es prima jode morje jode dach jode ovend schun widder Kall Tünnes Schäl Köbes Halve Hahn Himmel un Ääd Äädäppel Ävver Mädche Jung Veedel Dom Kölle kölsche Musik kölsches Lied kölscher Jung kölsches Mädche

\n""".split()

# Expanded everyday German vocabulary and compounds for practical T9 use.
common_words.extend("""
abends abends abholen abholst abholt abholte abholten abgerufen abgibst abgibt abgucken abklären abkläre abklärst abklärt abkühlen abkürzen abladen ablegen ablehnen abmachst abmacht abmelden abmeldest abmeldet abnehmen abnimmst abnimmt abräumen abschalten abschalte abschaltest abschaltet abschicken abschicke abschickst abschickt abschließen abschließe abschließt abschloss abschmecken abschreiben abschreibe abschreibst abschreibt abspülen abspüle abspülst abspült abstellen abstelle abstellst abstellt abwaschen abwasche abwäschst abwäscht abwarten abwarte abwartest abwartet abziehen abziehe abziehst abzieht
Achtung achtsam aktuell allerdings allmählich allgemein allgemeinbekannt allesamt also andernfalls andererseits angenehm angenehme angenehmer angenehmes anschließend anständig anstrengend anstrengende anstrengender anstrengendes ausreichend ausnahmsweise außerdem außerhalb automatisch automatisch
Bäckerei Bäcker Bäckerin Bäckertüte Bäckertheke Bäckertheke Bäckchen Bäckereiangebot Bäckereifachverkäuferin Bäckereifachverkäufer
Badezimmer Badewanne Badetuch Badezimmerteppich Badehose Badeanzug Badekleidung Badelatschen Badezimmerschrank
Bahnhofshalle Bahnhofsausgang Bahnhofseingang Bahnsteigkante Bahnsteigwechsel Bahnverspätung Zugverspätung Zugausfall Zugauskunft Zugticket Zugtickets Zugfahrt Zugfahrkarte Zugbegleiter Zugbegleiterin Zugbindung Zugverbindung Zugverbindungen
Behandlung Behandlungen Behandlungszimmer Behandlungsplan Behandlungszeit Behandlungsbeginn Befund Befunde Befundbericht Begleitung Begleitperson Begleitpersonen Behörde Behördenbescheid Behördengang Beratung Beratungstermin Beratungsstelle Beratungsstellen
Bequem bequem bequeme bequemer bequemes besonders bestimmt bestenfalls bestenfalls besser bessere besserer besseres bestens beträchtlich bequemlichkeit
Bilderbuch Bildschirme Bildschirmfoto Bildschirmtastatur Bildschirmhelligkeit Bildschirmgröße Bildbearbeitung Bilddatei Bilddateien Bildersammlung Bildnachricht Bildnachrichten Bildqualität Bildschirmsperre
Briefkasten Briefmarke Briefumschlag Briefpapier Briefwechsel Brieffreund Briefverkehr Briefsendung Briefzustellung Briefträger
Brotaufstrich Brotbackautomat Brotbacken Brotzeit Brötchentüte Brötchenkrümel Brötchensorte Brötchensorten
Busfahrplan Busfahrt Busfahrer Busfahrerin Bushaltestelle Buslinie Buslinien Busverbindung Busverbindungen Busbahnhof Bussteig
Dachboden Dachfenster Dachgeschoss Dachrinne Dachterrasse Dachziegel Dachschaden Dachdecker Dachdeckerin
Dankeschön danke dir danke schön danke sehr dankeschön Dankbarkeit dankbar dankbare dankbarer dankbares
Daten Datenbank Datensicherung Datenverlust Datenschutz Datenschutzerklärung Datenverbindung Datentarif Datenvolumen Dateneingabe Datenfeld Datensatz Datensätze
Deckenlampe Deckenleuchte Deckenventilator Deckenhöhe Deckenbezug Deckel Deckchen Decke Decken
Dienstagabend Dienstagmorgen Dienstagnachmittag Donnerstagnachmittag Freitagabend Freitagmorgen Samstagabend Sonntagmorgen Sonntagnachmittag Sonntagsbraten
Doppelzimmer Doppelbett Doppelpack Doppelpunkt Doppelklick Doppelbuchung Doppelbelegung Doppelhaushälfte Doppelstecker
Druckerpapier Druckerpatrone Druckerpatronen Druckauftrag Drucktaste Druckknopf Druckfehler Druckqualität Druckergebnis
Einkaufswagen Einkaufszettel Einkaufsliste Einkaufslisten Einkaufstasche Einkaufstüte Einkaufszentrum Einkaufsmöglichkeit Einkaufsmarkt Einkaufsstraße Einkaufspreis
Einladungskarte Einladungskarten Einladungstext Einladungen Einlass Eintritt Eintrittspreis Eintrittskarte Eintrittskarten Eintrittskartenverkauf Eintrittskartenbestellung
Einrichtung Einrichtungshaus Einrichtungsgegenstand Einrichtungsgegenstände Einrichtungsstil Einrichtungsberatung Einrichtungskosten Einrichtungsgegenstand
Erinnerungsfoto Erinnerungsfotos Erinnerungsstück Erinnerungsstücke Erinnerungslücke Erinnerungslücken Erinnerungshilfe Erinnerungshilfen Erinnerungsvermögen
Fahrkartenautomat Fahrkartenautomaten Fahrkartenkontrolle Fahrkartenkontrolleur Fahrkartenkontrolleurin Fahrkartenverkauf Fahrkartenbuchung Fahrkartenpreis Fahrkartenentwertung
Familienabend Familienausflug Familienbesuch Familienfeier Familienfest Familienfoto Familienfotos Familiengeschichte Familienmitglied Familienmitglieder Familienname Familiennamen Familienplanung Familienurlaub Familienzimmer
Fernbedienung Fernbedienungen Fernsehprogramm Fernsehgerät Fernsehabend Fernsehbild Fernsehkanal Fernsehsender Fernsehserie Fernsehzeitung Fernsehzimmer
Feueralarm Feuerlöscher Feuerwehrmann Feuerwehrfrau Feuerwehrfahrzeug Feuerwehrhaus Feuerwehrwache Feuerwehrzufahrt
Fragebogen Fragebögen Fragesteller Fragestellerin Fragezeichen Fragestunde Fragestellung Fragestellungen
Freundeskreis Freundeskreise Freundschaft Freundschaften Freundschaftsanfrage Freundschaftsdienst Freundschaftsbesuch Freundschaftsbrief Freundschaftsgeschenk
Frühstücksei Frühstücksbrot Frühstücksbrötchen Frühstückskaffee Frühstückstisch Frühstückszeit Frühstücksraum Frühstücksbuffet Frühstücksbuffets
Geburtstagskarte Geburtstagskarten Geburtstagskind Geburtstagskinder Geburtstagsfeier Geburtstagsgeschenk Geburtstagsgeschenke Geburtstagsgruß Geburtstagsgrüße Geburtstagswunsch Geburtstagswünsche Geburtstagsliste Geburtstagskalender
Geldautomat Geldautomaten Geldbeutel Geldbörse Geldschein Geldscheine Geldkarte Geldkarten Geldüberweisung Geldabhebung Geldbetrag Geldbeträge Geldgeschenk Geldgeschenke Geldbeitrag Geldbeiträge Geldscheinfach
Gemeinschaftsraum Gemeinschaftsgefühl Gemeinschaftsarbeit Gemeinschaftsveranstaltung Gemeinschaftsveranstaltungen Gemeindesaal Gemeindeverwaltung Gemeinderat Gemeinderätin Gemeindemitglied Gemeindemitglieder
Geschirrspüler Geschirrhandtuch Geschirrtuch Geschirrkorb Geschirrspülmittel Geschirrspülmaschine Geschirrset Geschirrsets Geschirrablage
Gesundheitsamt Gesundheitskarte Gesundheitswesen Gesundheitszustand Gesundheitsfrage Gesundheitsfragen Gesundheitssystem Gesundheitsvorsorge Gesundheitsberatung Gesundheitsberatungstermin Gesundheitscheck
Glückwunschkarte Glückwunschkarten Glückwunschtext Glückwunschtexte Glückwunschlied Glückwunschlieder Glücksmoment Glücksmomente Glücksgefühl Glücksgefühle Glückspilz Glückspilze
Handtasche Handtaschen Handtuch Handtücher Handtuchhalter Handtuchwärmer Handgepäck Handgepäckstück Handgepäckstücke Handarbeit Handarbeiten Handarbeitsladen Handarbeitsgruppe Handarbeitsgruppen
Hausarzt Hausärztin Hausärzte Hausärztinnen Hausbesuch Hausbesuche Hausordnung Hausverwaltung Hausmeister Hausmeisterin Hausmeisterdienst Hausnummer Hausnummern Hausrat Hausratversicherung Haustür Haustiere Haustier Haustierarzt Haustierärztin
Heizkörper Heizungsanlage Heizungsbauer Heizkosten Heizkostenabrechnung Heizungsproblem Heizungsventil Heizlüfter Heizkissen Heizdecke
Hilfeleistung Hilfsangebot Hilfsangebote Hilfsbereitschaft hilfsbereit Hilfsbedürftig Hilfsbedürftige Hilfsmittel Hilfsmitteln Hilfsorganisation Hilfsorganisationen Hilferuf Hilferufe Hilfskraft Hilfskräfte
Hochzeitsfeier Hochzeitsfoto Hochzeitsfotos Hochzeitsgeschenk Hochzeitsgeschenke Hochzeitskarte Hochzeitskarten Hochzeitskleid Hochzeitskleider Hochzeitsreise Hochzeitsring Hochzeitsringe Hochzeitsdatum
Hörgerät Hörgeräte Hörgerätebatterie Hörgerätebatterien Hörtest Hörtests Hörvermögen Hörverlust Hörhilfe Hörhilfen Hörbuch Hörbücher Hörspiel Hörspiele Hörspielfolge
Informationstafel Informationstafeln Informationsblatt Informationsblätter Informationsveranstaltung Informationsveranstaltungen Informationsgespräch Informationsgespräche Informationsmaterial Informationsmaterialien Informationsschreiben Informationsschreiben
Kaffeetasse Kaffeebecher Kaffeekanne Kaffeemaschine Kaffeepad Kaffeepads Kaffeebohne Kaffeebohnen Kaffeefilter Kaffeepulver Kaffeevollautomat Kaffeevollautomaten Kaffeezeit Kaffeepause
Kartenleser Kartenlesegerät Kartenlesegeräte Kartenzahlung Kartenzahlungen Kartenspiel Kartenspiele Karton Kartons Kartenständer Kartenhalter Kartenfach Kartenfach
Kellertür Kellertreppe Kellerfenster Kellerraum Kellerwohnung Kellerabteil Kellerregal Kellerlicht Kellerlampe Kellerdecke
Kindersitz Kinderwagen Kinderzimmer Kinderbett Kinderkleidung Kinderarzt Kinderärztin Kinderärzte Kindergeld Kindergeburtstag Kindergeburtstage Kinderfest Kinderfeste Kinderbuch Kinderbücher Kinderlied Kinderlieder Kinderzimmer
Kleiderbügel Kleiderschrank Kleidergröße Kleidergrößen Kleidertasche Kleidungsstück Kleidungsstücke Kleidungsstil Kleiderständer Kleiderhaken Kleiderkammer Kleiderladen
Kopfschmerz Kopfschmerzen Kopfschmerztablette Kopfschmerztabletten Kopfhöreranschluss Kopfhörerkabel Kopfhörertasche Kopfhörerakku Kopfhörerlautstärke Kopfhörerverbindung Kopfhörerverbindungen
Krankenhaus Krankenhausaufenthalt Krankenhausbesuch Krankenhausbett Krankenhauszimmer Krankenhausarzt Krankenhausärztin Krankenversicherung Krankenkasse Krankenkassenkarte Krankenkarte Krankmeldung Krankenschein Krankentransport Krankentransporte
Küchenarbeit Küchenarbeitsplatte Küchenfenster Küchenschrank Küchenstuhl Küchentisch Küchengerät Küchengeräte Küchenmaschine Küchenmaschinen Küchenrolle Küchenpapier Küchenhandtuch Küchenwaage Küchentuch Küchenlicht
Kühlschrankfach Kühlschranktür Kühlschranktemperatur Kühlschrankinhalt Kühlschrankmagnet Kühlschrankmagnete Kühlschranklampe Kühlschrankregal Kühltruhe Kühlbox Kühlakku Kühlakkus
Ladegerät Ladegeräte Ladekabel Ladekabelanschluss Ladestation Ladestationen Ladebuchse Ladebuchsen Ladezeit Ladezeiten Ladeanzeige Ladegerätanschluss
Lebensmittelgeschäft Lebensmittelgeschäfte Lebensmittelmarkt Lebensmittelmärkte Lebensmittelgeschäft Lebensmittelabteilung Lebensmittelabteilungen Lebensmittelvergiftung Lebensmittelunverträglichkeit Lebensmittelallergie Lebensmittelallergien Lebensmittelvorrat Lebensmittelvorräte
Lieferdienst Lieferdienste Lieferadresse Lieferadressen Lieferzeit Lieferzeiten Liefertermin Liefertermine Lieferstatus Lieferverfolgung Lieferwagen Lieferfahrer Lieferfahrerin Lieferkosten Liefergebühr Liefergebühren
Lichtschalter Lichtschalter Lichtschalter Lichtschalter Lichtschalter Lichtschalter Lichtschalter Lichtschalter Lichtschalter Lichtschalter Lichtschalter Lichtschalter
Mahlzeit Mahlzeiten Mittagessen Abendessen Frühstück Mittagspause Abendbrot Abendbrotzeit Mittagszeit Abendzeit Essenszeit Essensplan Speiseplan Speisekarte Speisenfolge
Medikamentenplan Medikamentenliste Medikamentenschachtel Medikamentenschrank Medikamenteneinnahme Medikamenteneinnahmezeiten Medikamentendosis Medikamentendosierung Medikamentenpackung Medikamentenpackungen Arzneimittel Arzneimittelplan Arzneimittelliste
Mitteilung Mitteilungen Mitteilungsblatt Mitteilungsblätter Mitteilungszentrale Mitteilungsfunktion Mitteilungsfunktionen Mitteilungsdienst Mitteilungsdienste Mitteilungsfeld Mitteilungsfelder
Nachbarschaftshilfe Nachbarschaftshilfen Nachbarhaus Nachbarhäuser Nachbarwohnung Nachbarwohnungen Nachbarin Nachbarinnen Nachbarschaftsfest Nachbarschaftsfeste Nachbarschaftstreffen Nachbarschaftstreffen
Nachrichtenverlauf Nachrichtenverläufe Nachrichtendienst Nachrichtendienste Nachrichtenfunktion Nachrichtenfunktionen Nachrichtenfeld Nachrichtenfelder Nachrichtenübersicht Nachrichtenübersichten Nachrichtenton Nachrichtentöne Nachrichtensymbol Nachrichtensymbole
Notfall Notfälle Notfallnummer Notfallnummern Notfallkontakt Notfallkontakte Notfallknopf Notfallknöpfe Notruf Notrufe Notrufnummer Notrufnummern Notfallhilfe Notfallhelfer Notfallhelferin Notfallplan Notfallpläne
Oberarm Oberarme Oberkörper Oberteil Oberteile Obergeschoss Obergeschosse Oberlicht Oberlichter Oberfläche Oberflächen
Papierkorb Papierkörbe Papierrolle Papierrollen Papierformat Papierformate Papierstau Papierstapel Papierstapel Papierhandtuch Papierhandtücher Papiergeld Papiertaschentuch Papiertaschentücher
Parkausweis Parkausweise Parkhaus Parkhäuser Parkkarte Parkkarten Parkschein Parkscheine Parkautomat Parkautomaten Parkgebühr Parkgebühren Parkplatzsuche Parkplatzsuchen Parkplatzreservierung Parkplatzreservierungen
Passbild Passbilder Personalausweis Personalausweise Reisepass Reisepässe Führerschein Führerscheine Führerscheinprüfung Führerscheinverlust Führerscheinantrag
Pflegebett Pflegebetten Pflegegrad Pflegegrade Pflegeheim Pflegeheime Pflegekraft Pflegekräfte Pflegepersonal Pflegeplan Pflegedienst Pflegedienste Pflegedokumentation Pflegeversicherung Pflegeversicherung Pflegeberatung Pflegeberater Pflegeberaterin
Posteingang Postausgang Postfach Postfächer Postzustellung Postzusteller Postzustellerin Postsendung Postsendungen Postkarte Postkarten Postleitzahl Postleitzahlen Postfiliale Postfilialen
Rechnung Rechnungskopie Rechnungskopien Rechnungsbetrag Rechnungsbeträge Rechnungsdatum Rechnungsnummer Rechnungsnummern Rechnungsanschrift Rechnungsadresse Rechnungsadressen Rechnungsprüfung Rechnungskontrolle Rechnungswesen Rechnungswesen
Regenjacke Regenjacken Regenschirm Regenschirme Regenhose Regenhosen Regenmantel Regenmäntel Regenwetter Regenbogen Regenbögen Regenwolke Regenwolken Regentropfen Regentropfen
Reisebüro Reisebüros Reiseplanung Reiseplan Reisepläne Reiseveranstalter Reiseveranstalterin Reiseveranstaltungen Reiseunterlagen Reiseunterkunft Reiseunterkünfte Reisebegleitung Reisebegleiter Reisebegleiterin Reisegepäck Reisegepäckstück
Schlafanzug Schlafanzüge Schlafanzughose Schlafanzugoberteil Schlafanzugoberteile Schlafanzimmer Schlafzimmermöbel Schlafzimmerlampe Schlafzimmerfenster Schlafzimmertür Schlafenszeit Schlafrhythmus Schlafqualität Schlafprobleme Schlafmittel Schlafmütze
Schlüsselbund Schlüsselbunde Schlüsselbrett Schlüsselanhänger Schlüsselanhänger Schlüsselkarte Schlüsselkästchen Schlüsselnotdienst Schlüsselnotdienste Schlüsselverlust Schlüsselkopie Schlüsselkopien
Schmerzmittel Schmerztablette Schmerztabletten Schmerzgel Schmerzsalbe Schmerzpflaster Schmerzpflaster Schmerztherapie Schmerztherapien Schmerzbehandlung Schmerzbehandlungen Schmerzklinik Schmerzkliniken Schmerzambulanz Schmerzambulanzen
Schreibblock Schreibblöcke Schreibheft Schreibhefte Schreibmappe Schreibmappen Schreibpapier Schreibwaren Schreibwarengeschäft Schreibwarengeschäfte Schreibfehler Schreibfehlerkorrektur Schreibprogramm Schreibprogramme Schreibstil Schreibstile
Schuhgeschäft Schuhgeschäfte Schuhgröße Schuhgrößen Schuhschrank Schuhregal Schuhcreme Schuhbürste Schuhsohle Schuhsohlen Schuhband Schuhbänder Schuhkarton Schuhkartons
Sitzgelegenheit Sitzgelegenheiten Sitzplatz Sitzplätze Sitzkissen Sitzkissen Sitzbank Sitzbänke Sitzordnung Sitzordnungen Sitzplan Sitzpläne Sitzplatzreservierung Sitzplatzreservierungen Sitzplatzkarte Sitzplatzkarten
Smartphone Smartphones Handyhülle Handyhüllen Handydisplay Handydisplays Handyakku Handyspeicher Handyvertrag Handyverträge Handyrechnung Handynummer Handynummern Handyhalter Handyhalterung Handytasche Handytaschen Handykamera Handykameras
Sprachnachricht Sprachnachrichten Sprachaufnahme Sprachaufnahmen Sprachsteuerung Sprachassistent Sprachassistenten Sprachbefehl Sprachbefehle Spracherkennung Spracheingabe Sprachausgabe Sprachpaket Sprachpakete Sprachdatei Sprachdateien Sprachmodell Sprachmodelle
Stadtverwaltung Stadtverwaltungen Stadtmitte Stadtkern Stadtzentrum Stadtgebiet Stadtplan Stadtpläne Stadtführung Stadtführungen Stadtrundgang Stadtrundgänge Stadtfest Stadtfeste Stadtteil Stadtteile Stadtteilfest Stadtteilfeste
Standquartier Standquartiere Standquartiereröffnung Standquartiereröffnungen Standquartierbesuch Standquartierbesuche Standquartierdienst Standquartierdienste Standquartierliste Standquartierlisten
Tagesablauf Tagesabläufe Tagesausflug Tagesausflüge Tageskarte Tageskarten Tageslicht Tageslichtlampe Tagesordnung Tagesordnungen Tagespflege Tagespflegen Tageszeit Tageszeiten Tageszeitung Tageszeitungen
Tastendruck Tastatur Tastaturen Tastaturbelegung Tastaturbelegungen Tastaturtaste Tastaturtasten Tastaturfeld Tastaturfelder Tastaturkürzel Tastaturkürzel Tastaturlayout Tastaturlayouts Tastaturanschlag Tastaturanschläge Tastatureinstellung Tastatureinstellungen Tastaturgröße Tastaturgrößen
Telefonanruf Telefonanrufe Telefonbuch Telefonbücher Telefonkarte Telefonkarten Telefonleitung Telefonleitungen Telefonanbieter Telefonanbieter Telefonanbieterin Telefonrechnung Telefonrechnungen Telefongespräch Telefongespräche Telefonkontakt Telefonkontakte Telefonnummer Telefonnummern Telefonzelle Telefonzellen Telefonverbindung Telefonverbindungen
Terminabsage Terminabsagen Terminänderung Terminänderungen Terminanfrage Terminanfragen Terminkalender Terminkalender Terminliste Terminlisten Terminvorschlag Terminvorschläge Terminvereinbarung Terminvereinbarungen Terminbestätigung Terminbestätigungen Terminplanung Terminplanungen Terminerinnerung Terminerinnerungen
Treppenhaus Treppenhäuser Treppenstufe Treppenstufen Treppengeländer Treppengeländer Treppenlift Treppenlifte Treppensteigen Treppenhausreinigung Treppenhauslicht
Überweisung Überweisungen Überweisungsträger Überweisungsträger Überweisungsschein Überweisungsscheine Überweisungsbetrag Überweisungsbeträge Überweisungsdatum Überweisungsdaten
Veranstaltungsort Veranstaltungsorte Veranstaltungskalender Veranstaltungskalender Veranstaltungen Veranstaltungshinweis Veranstaltungshinweise Veranstaltungstermin Veranstaltungstermine Veranstaltungstechnik Veranstaltungsraum Veranstaltungsräume Veranstaltungsplanung Veranstaltungsplanungen Veranstaltungskarte Veranstaltungskarten Veranstaltungsbesuch Veranstaltungsbesuche
Verkehrsmeldung Verkehrsmeldungen Verkehrslage Verkehrsmittel Verkehrsmitteln Verkehrsverbindung Verkehrsverbindungen Verkehrsbetrieb Verkehrsbetriebe Verkehrsverbund Verkehrsverbünde Verkehrsstörung Verkehrsstörungen Verkehrsunfall Verkehrsunfälle
Verspätung Verspätungen Verspätungsanzeige Verspätungsanzeigen Verspätungsalarm Verspätungsalarme Verspätungsgrund Verspätungsgründe Verspätungsinformation Verspätungsinformationen
Wasserflasche Wasserflaschen Wasserkocher Wasserkocher Wasserhahn Wasserhähne Wasserleitung Wasserleitungen Wasserschaden Wasserschäden Wasserbett Wasserbetten Wasserfilter Wasserfilter Wasserqualität Wasserwaage Wasserglas Wassergläser
Weihnachtsabend Weihnachtsabende Weihnachtsbaum Weihnachtsbäume Weihnachtsfeier Weihnachtsfeiern Weihnachtsgeschenk Weihnachtsgeschenke Weihnachtskarte Weihnachtskarten Weihnachtsmarkt Weihnachtsmärkte Weihnachtsmann Weihnachtsmänner Weihnachtsmusik Weihnachtslieder Weihnachtszeit Weihnachtswunsch Weihnachtswünsche
Wohnungsbesichtigung Wohnungsbesichtigungen Wohnungsgeber Wohnungsgeberbestätigung Wohnungsgröße Wohnungsgrößen Wohnungsinhaber Wohnungsinhaberin Wohnungsinhaberinnen Wohnungsmarkt Wohnungsnot Wohnungsschlüssel Wohnungstür Wohnungswechsel Wohnungswechsel Wohnungsreinigung Wohnungsreinigungen Wohnungssuche Wohnungssuchen Wohnungsübergabe Wohnungsübergaben
Zahnarzt Zahnärztin Zahnärzte Zahnärztinnen Zahnarzttermin Zahnarzttermine Zahnarztpraxis Zahnarztpraxen Zahnbürste Zahnbürsten Zahnpasta Zahncreme Zahnschmerzen Zahnfleisch Zahnspange Zahnarztbesuch Zahnarztbesuche
Zahlendreher Zahlendreher Zahlendreher Zahlendreher Zahlenfolge Zahlenfolgen Zahlenreihe Zahlenreihen Zahlenkombination Zahlenkombinationen Zahlenfeld Zahlenfelder Zahlenblock Zahlenblöcke Zahlenformat Zahlenformate Zahleneingabe Zahleneingaben
Zettelwirtschaft Zettelkasten Zettelbox Zettelblock Zettelblöcke Zettelmappe Zettelsammlung Zettelsammlungen
zufrieden zufriedene zufriedener zufriedenes zufriedenheit unzufrieden unzufriedene unzufriedener unzufriedenes zuverlässig zuverlässige zuverlässiger zuverlässiges zuverlässig zuverlässig zuverlässig
""".split())

common_decl = '    private val commonWords = """' + " ".join(dict.fromkeys(common_words)) + '""".split(" ")\n\n'
s = s.replace("    private val words = listOf(", common_decl + "    private val words = listOf(", 1)
s = s.replace("(words + usage.getStringSet(\"personal_words\", emptySet()).orEmpty())", "(words + commonWords + usage.getStringSet(\"personal_words\", emptySet()).orEmpty())", 1)
start = s.index("    private fun candidates(): List<String> {")
end = s.index("\n    private fun refreshSuggestions()", start)

replacement = """    private fun candidates(): List<String> {
        if (digits.isEmpty()) return emptyList()
        val all = (words + commonWords + usage.getStringSet("personal_words", emptySet()).orEmpty())
            .filter { w -> w.isNotBlank() && w.all { it.isLetter() } }.distinct()
        val encoded = all.associateWith { word -> word.map { encode(it) }.joinToString("") }
        val exact = encoded.filterValues { it.startsWith(digits) }.keys
        val pool = if (exact.isNotEmpty()) exact else encoded.filterValues { code ->
            code.length >= digits.length && editDistance(digits, code.take(digits.length)) <= 1
        }.keys
        return pool.sortedWith(
            compareBy<String> { word ->
                val code = encoded[word].orEmpty()
                if (code == digits) 0 else if (code.startsWith(digits)) 1 else 2
            }
                .thenBy { word -> editDistance(digits, encoded[word].orEmpty().take(digits.length)) }
                .thenBy { word -> if (word.length == digits.length) 0 else 1 }
                .thenByDescending { word -> usage.getInt("freq_${word.lowercase()}", 0) }
                .thenBy { word -> commonRank(word) }
                .thenBy { word -> word.length }
        ).take(5)
    }
"""
s = s[:start] + replacement + s[end:]

# Never show the raw digit sequence as a word suggestion when no dictionary match exists.
old = '''        if (found.isEmpty()) {
            addSuggestion(digits) { commitWord(digits) }
        } else {
            found.forEach { word -> addSuggestion(if (shift) word.replaceFirstChar { it.uppercase() } else word) { commitWord(word) } }
        }'''
new = '''        if (found.isEmpty()) {
            addSuggestion("Kein Wort") { }
        } else {
            found.forEach { word -> addSuggestion(if (shift) word.replaceFirstChar { it.uppercase() } else word) { commitWord(word) } }
        }'''
if old not in s:
    raise SystemExit("Vorschlagsbereich nicht gefunden; Quelldatei unverändert.")
s = s.replace(old, new, 1)

helper = """    private fun editDistance(a: String, b: String): Int {
        if (a == b) return 0
        if (a.isEmpty()) return b.length
        if (b.isEmpty()) return a.length
        var previous = IntArray(b.length + 1) { it }
        for (i in a.indices) {
            val current = IntArray(b.length + 1)
            current[0] = i + 1
            for (j in b.indices) {
                val cost = if (a[i] == b[j]) 0 else 1
                current[j + 1] = minOf(
                    current[j] + 1,
                    previous[j + 1] + 1,
                    previous[j] + cost
                )
            }
            previous = current
        }
        return previous[b.length]
    }

"""
marker = "    private fun candidates(): List<String> {"
if "private fun editDistance(" not in s:
    s = s.replace(marker, helper + marker, 1)
p.write_text(s)


# --- MikaT9 compact dark toolbar, emoji picker and dictionary panel ---
s = p.read_text()
s = s.replace('    private var shift = true\n', '    private var shift = true\n    private var qwertzMode = false\n    private var showEmoji = false\n    private var showDictionary = false\n    private var koelschMode = false\n    private var qwertzTyped = ""\n')
s = s.replace('setBackgroundColor(Color.rgb(238, 232, 239))', 'setBackgroundColor(Color.rgb(20, 23, 29))')
s = s.replace('setTextColor(Color.rgb(55, 42, 57))', 'setTextColor(Color.WHITE)')
s = s.replace('rounded(if (key == "0") 0xFFFFFDFE.toInt() else 0xFFFFFFFF.toInt())', 'rounded(if (key == "0") 0xFF087F8C.toInt() else 0xFF343A46.toInt())')
s = s.replace('LinearLayout.LayoutParams(-1, dp(40))', 'LinearLayout.LayoutParams(-1, dp(34))', 1)
toolbar = """        val toolbar = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER }
        fun tool(label: String, active: Boolean = false, action: () -> Unit) {
            val b = Button(this).apply {
                text = label; textSize = 10f; isAllCaps = false; setPadding(dp(2), 0, dp(2), 0)
                setTextColor(Color.WHITE); background = rounded(if (active) 0xFF087F8C.toInt() else 0xFF343A46.toInt())
                setOnClickListener { action() }
            }
            toolbar.addView(b, LinearLayout.LayoutParams(0, dp(32), 1f).apply { setMargins(dp(2), dp(2), dp(2), dp(2)) })
        }
        tool("T9", !qwertzMode && !showEmoji && !showDictionary) { qwertzMode=false; showEmoji=false; showDictionary=false; digits=""; setInputView(onCreateInputView()) }
        tool("QWERTZ", qwertzMode) { qwertzMode=true; showEmoji=false; showDictionary=false; digits=""; setInputView(onCreateInputView()) }
        tool("😊", showEmoji) { showEmoji=!showEmoji; showDictionary=false; setInputView(onCreateInputView()) }
        tool("📖 Wörter", showDictionary) { showDictionary=!showDictionary; showEmoji=false; setInputView(onCreateInputView()) }
        root.addView(toolbar, LinearLayout.LayoutParams(-1, dp(36)))
        if (showEmoji) {
            val emojiRows = listOf("😀 😃 😄 😁 😆 😊 🙂 🙃 😉 😍", "😘 😗 😙 😚 😋 😛 😜 🤗 🤔 🤣", "❤️ 🧡 💛 💚 💙 💜 🖤 🤍 💕 💖", "👍 👎 👏 🙏 💪 🎉 🎊 🥳 🌹 ☀️")
            emojiRows.forEach { row ->
                val line = LinearLayout(this).apply { orientation=LinearLayout.HORIZONTAL; gravity=Gravity.CENTER }
                row.split(" ").forEach { emoji ->
                    val b=Button(this).apply { text=emoji; contentDescription="Emoji $emoji"; textSize=21f; isAllCaps=false; isClickable=true; isFocusable=false; minHeight=dp(44); setPadding(0,0,0,0); background=rounded(0xFF343A46.toInt()); setTextColor(Color.WHITE); setOnClickListener { currentInputConnection?.commitText(emoji,1); requestShowSelf(0) } }
                    line.addView(b, LinearLayout.LayoutParams(0,dp(38),1f).apply { setMargins(dp(1),dp(1),dp(1),dp(1)) })
                }
                root.addView(line)
            }
            refreshSuggestions(); return root
        }
        if (showDictionary) {
            val title = TextView(this).apply { text=if (koelschMode) "Kölsch-Wörterbuch" else "Deutsches Wörterbuch"; textSize=16f; gravity=Gravity.CENTER; setTextColor(Color.WHITE) }
            root.addView(title, LinearLayout.LayoutParams(-1,dp(32)))
            val tabs=LinearLayout(this).apply { orientation=LinearLayout.HORIZONTAL }
            listOf("Deutsch","Kölsch").forEachIndexed { i, label ->
                val b=Button(this).apply { text=label; textSize=11f; isAllCaps=false; setTextColor(Color.WHITE); background=rounded(if ((i==1)==koelschMode) 0xFF087F8C.toInt() else 0xFF343A46.toInt()); setOnClickListener { koelschMode=i==1; setInputView(onCreateInputView()) } }
                tabs.addView(b,LinearLayout.LayoutParams(0,dp(34),1f).apply { setMargins(dp(2),dp(2),dp(2),dp(2)) })
            }
            root.addView(tabs)
            val koelsch = setOf("alaaf","oeskerche","fastelovend","zoch","jeck","kamelle","strüßjer","bützje","köbes","pänz","hätz","fründe","jode","morje","ovend","fööss","veedel","joot","tünnes","schäl","ävv er".replace(" ",""))
            val dictWords = (words + commonWords + usage.getStringSet("personal_words", emptySet()).orEmpty()).distinct().filter { (it.lowercase() in koelsch) == koelschMode }
            val dictionaryScroll = android.widget.ScrollView(this)
            val dictionaryList = LinearLayout(this).apply { orientation=LinearLayout.VERTICAL }
            dictWords.forEach { word ->
                val t=Button(this).apply { text=word; textSize=17f; gravity=android.view.Gravity.START or android.view.Gravity.CENTER_VERTICAL; isAllCaps=false; isClickable=true; isFocusable=false; setTextColor(0xFFE7EAF0.toInt()); background=rounded(0xFF343A46.toInt()); setPadding(dp(16),dp(4),dp(16),dp(4)); setOnClickListener { currentInputConnection?.commitText(word,1); requestShowSelf(0) } }
                dictionaryList.addView(t,LinearLayout.LayoutParams(-1,dp(40)))
            }
            dictionaryScroll.addView(dictionaryList)
            root.addView(dictionaryScroll,LinearLayout.LayoutParams(-1,0,1f))
            refreshSuggestions(); return root
        }
        if (qwertzMode) {
            val keyRows = listOf("Q W E R T Z U I O P", "A S D F G H J K L", "Y X C V B N M Ä Ö Ü", "⇧ ␣ ⌫ ↵")
            keyRows.forEach { row ->
                val line = LinearLayout(this).apply { orientation=LinearLayout.HORIZONTAL }
                row.split(" ").forEach { key ->
                    val b=Button(this).apply { text=key; textSize=if (key.length>1) 13f else 17f; isAllCaps=false; setPadding(0,0,0,0); setTextColor(Color.WHITE); background=rounded(0xFF343A46.toInt()); setOnClickListener { when(key) { "⇧" -> shift=!shift; "⌫" -> { if(qwertzTyped.isNotEmpty()) qwertzTyped=qwertzTyped.dropLast(1); currentInputConnection?.deleteSurroundingText(1,0) }; "␣" -> { currentInputConnection?.commitText(" ",1); qwertzTyped="" }; "↵" -> { currentInputConnection?.sendKeyEvent(android.view.KeyEvent(android.view.KeyEvent.ACTION_DOWN, android.view.KeyEvent.KEYCODE_ENTER)); qwertzTyped="" }; else -> { val typed=if(shift) key else key.lowercase(); currentInputConnection?.commitText(typed,1); qwertzTyped += typed.lowercase(); shift=false } }; refreshSuggestions() } }
                    line.addView(b,LinearLayout.LayoutParams(0,dp(43),1f).apply { setMargins(dp(2),dp(2),dp(2),dp(2)) })
                }
                root.addView(line)
            }
            refreshSuggestions(); return root
        }
"""
mode_anchor = '        val mode = Button(this).apply {'
qwertz_anchor = '        if (qwertzMode) {'
if mode_anchor in s:
    start = s.index(mode_anchor)
    end = s.index(qwertz_anchor, start)
    s = s[:start] + toolbar + s[end:]
elif qwertz_anchor in s:
    # The source has a newer toolbar layout; insert before the existing key-layout branch.
    s = s.replace(qwertz_anchor, toolbar + qwertz_anchor, 1)
else:
    # Current project uses a compact T9 layout without a legacy mode button.
    rows_anchor = '        val rows = listOf('
    if rows_anchor not in s:
        raise SystemExit('T9-Tastenbereich nicht gefunden; Quelldatei bleibt unverändert.')
    s = s.replace(rows_anchor, toolbar + rows_anchor, 1)

# QWERTZ word suggestions: match the currently typed prefix from the dictionary.
refresh_anchor = '    private fun refreshSuggestions() {'
refresh_code = '''    private fun refreshSuggestions() {
        if (qwertzMode && qwertzTyped.isNotEmpty()) {
            val prefix = qwertzTyped.lowercase()
            val matches = (words + commonWords + usage.getStringSet("personal_words", emptySet()).orEmpty())
                .filter { it.startsWith(prefix, ignoreCase = true) && it.isNotBlank() }
                .distinct()
                .sortedWith(compareBy<String> { -usage.getInt("freq_${it.lowercase()}", 0) }.thenBy { it.length })
                .take(5)
            suggestions.removeAllViews()
            if (matches.isEmpty()) addSuggestion("Kein Wort") { }
            else matches.forEach { word ->
                addSuggestion(word) {
                    currentInputConnection?.deleteSurroundingText(qwertzTyped.length, 0)
                    currentInputConnection?.commitText(word, 1)
                    qwertzTyped = ""
                    refreshSuggestions()
                }
            }
            return
        }'''
if refresh_anchor not in s:
    raise SystemExit("Vorschlagsfunktion nicht gefunden; Quelldatei bleibt unverändert.")
s = s.replace(refresh_anchor, refresh_code, 1)
# Keep the keyboard content clear of Android's bottom navigation area.
s = s.replace('setPadding(7, 7, 7, 10)', 'setPadding(7, 7, 7, dp(56))')

# Improve contrast for the word preview and make T9 punctuation individually selectable.
s = s.replace('import android.widget.TextView\n', 'import android.widget.TextView\nimport android.widget.PopupMenu\n')
s = s.replace('setTextColor(Color.rgb(92,45,80))', 'setTextColor(Color.WHITE)')
s = s.replace('setTextColor(Color.rgb(92, 45, 80))', 'setTextColor(Color.WHITE)')
s = s.replace('setTextColor(Color.rgb(92,45,80))', 'setTextColor(Color.WHITE)')
s = s.replace('setTextColor(Color.rgb(92, 45, 80))', 'setTextColor(Color.WHITE)')
s = s.replace('setTextColor(Color.rgb(55,42,57))', 'setTextColor(Color.WHITE)')
s = s.replace('setOnClickListener { handleT9(key) }', '''setOnClickListener {
                            if (key == "1") {
                                PopupMenu(this@MikaT9Service, b).apply {
                                    listOf(".", ",", "?", "!").forEach { symbol ->
                                        menu.add(symbol).setOnMenuItemClickListener {
                                            currentInputConnection?.commitText(symbol, 1)
                                            true
                                        }
                                    }
                                    show()
                                }
                            } else handleT9(key)
                        }''')
p.write_text(s)
