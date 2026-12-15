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
                .thenByDescending { word -> usage.getInt("freq_\u0024{word.lowercase()}", 0) }
                .thenBy { word -> commonRank(word) }
                .thenBy { word -> word.length }
        ).take(5)
    }
"""
p.write_text(s[:start] + replacement + s[end:])
