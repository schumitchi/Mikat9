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
viel viele mehr weniger genug wenig alle alles etwas nichts jemand niemand jeder jede jedes
erst zuerst dann danach vorher später zuletzt wieder noch schon gerade geradeaus vielleicht bestimmt
links rechts oben unten vorne hinten innen außen neben zwischen über unter vor hinter
ichs du es mir dir ihm ihr ihnen uns euch mein dein sein ihr unser euer
Montag Dienstag Mittwoch Donnerstag Freitag Samstag Sonntag Januar Februar März April Mai Juni Juli August September Oktober November Dezember
Peter Mika Michaela Mama Papa Schatz Liebling Danke Bitte Euskirchen Oeskerche
auf an aus bei mit nach von zu zum zur im ins am ans beim vom fürs über unter vor hinter
bitte danke entschuldigung sorry gern gerne vielleicht hoffentlich natürlich wirklich bestimmt
fertig klappt funktioniert funktioniert nicht geht gehts geht es stimmt passt fehlt kommt schon

Alaaf Oeskerche Oeskerchelaaf Fastelovend Fasteloven Fastelovends Karneval Karnevalszug Zoch Dreigestirn Prinz Bauer Jungfrau Jeck Jecke Jecken Narren Narrenzunft Sitzung Kostüm Kamelle Strüßjer Bützje Bützche Fööss Pänz Panz kölsch Kölsche Kölscher Kölsches Kölscheland Köbes Halve Hahn Himmel un Ääd Ääd Äädäppel Äädäppelschloot Ävver wat wells de maache wat fott es es fott et kütt wie et kütt Et hätt noch immer jot jejange Jode Dach Jode Morje Jode Ovend Do bes jeck Dat es prima Isch han dich jään mer losse de Dom in Kölle Kölle Alaaf Oeskerche Alaaf Öööös Kirche Alaaf Mädche Jung Kall Tünnes Schäl Trömmelche Veedel Hätz Hätzje Fründe Fründin Fründschaft Minsch Lück Jlöck Jlöckwunsch schönste herrlich fiere fiere feiern schun widder wat wor dat schön loss mer fiere loss jonn mer jonn janz joot joot jootes jooten
""".split()
common_decl = '    private val commonWords = """' + " ".join(dict.fromkeys(common_words)) + '""".split(" ")\n\n'
s = s.replace("    private val words = listOf(", common_decl + "    private val words = listOf(", 1)
s = s.replace("(words + usage.getStringSet(\"personal_words\", emptySet()).orEmpty())", "(words + commonWords + usage.getStringSet(\"personal_words\", emptySet()).orEmpty())", 1)
start = s.index("    private fun candidates(): List<String> {")
end = s.index("\n    private fun refreshSuggestions()", start)

replacement = """    private fun candidates(): List<String> {
        if (digits.isEmpty()) return emptyList()
        val all = (words + usage.getStringSet("personal_words", emptySet()).orEmpty())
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
