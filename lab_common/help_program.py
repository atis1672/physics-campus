"""Help → "Using the program": what the windows and tools of every laboratory do, shared by all labs (lab_common.help_window shows
it as its own topic, after the list of commands). Each entry is one "## " section, (Turkish, English), in the same markup as the
theory modules. A patch that adds a tool to all laboratories adds its section here, in the same patch, so that the Help never
describes something the program cannot do yet (the tests check that every section has both languages and a heading)."""

SECTIONS = [
    ("""## Yardım penceresi
F1 (Yardım → Fizik ve matematik altyapısı) pencereyi açık sekmenin ve seçili deney türünün konusunda açar; soldaki listeden başka bir konu
ya da bölüm seçilebilir. Her deneyin altı bölümü vardır: model ve varsayımlar, denklemler, türetme, sayısal yöntem ve hata,
geçerlilik sınırı, kaynaklar. Denklemler programın hesapladıklarıdır.
    ⚠ ile başlayan sarı satır: modelin bilerek konmuş bir sınırı; o denklemin nerede geçerli olmadığını söyler
Arama kutusu bütün konularda arar; Enter ya da F3 sıradaki eşleşmeye gider. Dil seçimi programın dilinden bağımsızdır.
Yardım → Komutlar ve kullanım komut satırının sözdizimini ve izin verilen değer aralıklarını listeler.
""", """## Help window
F1 (Help → Physics and mathematics) opens the window at the topic of the open tab and the chosen kind of experiment; another topic
or section can be picked in the list on the left. Every experiment has six parts: model and assumptions, equations, derivation,
numerical method and error, limits of validity, sources. The equations are the ones the program computes.
    ⚠ a yellow line that starts like this: a deliberate limit of the model; it says where that equation does not hold
The search box searches all topics; Enter or F3 goes to the next match. The language choice is independent of the
program's language. Help → Commands and use lists the syntax of the command line and the allowed ranges of the values.
"""),
]
