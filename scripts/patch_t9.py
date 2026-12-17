from pathlib import Path

p = Path("MikaT9/app/src/main/java/de/mika/t9/MikaT9Service.kt")
s = p.read_text()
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
