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
                    val b=Button(this).apply { text=emoji; textSize=19f; isAllCaps=false; setPadding(0,0,0,0); background=rounded(0xFF343A46.toInt()); setTextColor(Color.WHITE); setOnClickListener { currentInputConnection?.commitText(emoji,1) } }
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
                val t=TextView(this).apply { text=word; textSize=18f; setTextColor(0xFFE7EAF0.toInt()); setPadding(dp(16),dp(6),dp(16),dp(6)); setOnClickListener { currentInputConnection?.commitText(word,1) } }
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
s = s.replace('setPadding(7, 7, 7, 10)', 'setPadding(7, 7, 7, dp(30))')
p.write_text(s)
