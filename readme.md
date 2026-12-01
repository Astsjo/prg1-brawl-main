# Brawl

[Info på kurswebben](https://programmering.jensa.dev/logik-och-repetition/milstolpe-brawl/milstolpe-brawl)

**Kort version:** du bygger ett fightingspel i terminalen, du mot datorn. Varje tur slår båda, skadan
slumpas, och kampen pågår tills någon har noll HP (hälsopoäng) kvar. Kraven är samma för alla, men
spelet är ditt: du bestämmer vem som slåss, vad spelaren kan välja och minst två egna idéer. Först
planerar du och skriver dina kort, sedan bygger du ett kort i taget. Inlämning/redovisning: torsdag 17 december.

Resten av den här filen slår du upp i när du behöver.

## Kom igång

1. Forka det här repot och klona ner din fork. Öppna den i VS Code.
2. Har du inte MD Kanban sedan Textäventyret, installera den:
   https://marketplace.visualstudio.com/items?itemName=jeddak.md-kanban
3. Öppna brädet i [brawl.kanban.md](./brawl.kanban.md). Flytta "Forka repot" till Done.

## Så jobbar du

1. **Planera och skriv dina kort.** Flytta "Planera och skriv dina kort" till In Progress och fyll
   i [planering.md](./planering.md). Där gör du om kravkorten till dina egna, mindre kort och lägger
   till minst två med egna idéer. Visa planen och korten för läraren innan du skriver kod.
2. **Ett kort i taget.** Flytta kortet till In Progress, skriv koden i [main.py](./main.py) och kör.
3. **Klart kort betyder commit och push.** Flytta kortet till Done, committa med kortets namn som
   meddelande och pusha direkt. Då hamnar koden och det flyttade kortet i samma commit.
4. **Kravkorten flyttas sist.** Ett kravkort går till Done när kravet är uppfyllt, alltså när dina
   kort för det är klara. Då fungerar kravkorten som checklista.
5. **Faserna längs vägen.** Fyll i [faser.md](./faser.md) medan du jobbar, inte i efterhand. Den är
   underlaget i teknik.
6. **Envisa fel** får en rad i [felsökningslog.md](./felsökningslog.md).

Brädet är ditt. Hinner du inte bli klar med ett kort under ett pass är kortet för stort, dela upp
det. Kommer du på något nytt, skriv ett kort. Visar sig ett kort onödigt, ta bort det. Bara
kravkorten ligger fast.

## AI

**Kort version:** tänk själv först. AI får hjälpa dig efter att du har försökt, aldrig i stället
för. Använder du AI, redovisa hur.

Brawl tränar problemlösning och felsökning: att dela upp ett problem, köra fast, hitta felet och
förstå varför det blev fel. Det är precis det AI gör åt dig om du låter den, och då tränar du inte
det du ska kunna på provet och i samtalet. Det är som att låta någon annan springa ditt
träningspass.

Kör du fast, gör så här i tur och ordning:

1. Läs felmeddelandet. Vilken rad pekar det på?
2. Spåra koden rad för rad. Vad borde variablerna innehålla, och vad innehåller de?
3. Skriv i felsökningsloggen vad som gick fel och varför du tror att det blev så.
4. Fråga en kompis eller läraren, eller AI. Fyll då i AI-fältet i loggen: vad du frågade, vad du
   fick och vad du gjorde med det.

Samma sak gäller om du använder AI till något utöver kraven, till exempel en idé från "Vill du mer".
Skriv under rubriken "AI jag använde" längst ner vad du frågade (prompten), vad du fick och vad du
ändrade. Koden du lämnar in ska du kunna förklara i samtalet, oavsett var den kommer ifrån.

## Kraven

**Spelet**

- Programmet frågar efter spelarens namn.
- Spelaren och fienden har varsin HP-variabel, och startvärdena syns när spelet börjar.
- Kampen är en `while`-loop som pågår så länge båda har mer än noll HP. Villkoret använder `and`.
- När loopen är slut avgör programmet vem som vann och skriver ut det.

**Varje tur**

- Spelaren väljer mellan minst två alternativ, och du bestämmer vilka. Till exempel 1 attackera,
  2 försvara, där försvar halverar skadan spelaren tar den turen.
- Valet är kraschsäkert: skriver någon `katt` ska programmet fråga igen, inte krascha.
- Båda slår med slumpad skada, inom var sitt intervall.
- Efter varje tur syns vem som slog, hur hårt och hur mycket HP som är kvar.

**En `for` med ett syfte**, till exempel:

- en HP-stapel, `for i in range(spelare_hp // 10):` som ritar ett tecken per tio HP, eller
- bäst av tre ronder, en `for` runt hela kampen.

**Mitt spel**

- Minst två kort med dina egna idéer, byggda och klara. De får vara små.

**Koden**

- Alla variabler i `snake_case`, till exempel `spelare_hp`, inte `SpelareHP`.
- Kommentarer som förklarar programmets delar.

## Vill du mer

Allt det här är frivilligt och kommer efter kraven. Plocka, gör om eller hitta på egna:

- **Kritiska träffar:** med 20 procents chans gör spelaren dubbel skada. Titta på `random.random()`.
- **Hälsopotion:** ett begränsat antal, som ett av valen varje tur.
- **Fler ronder:** en ny och starkare fiende när den förra besegrats. Hur många klarar du?
- **Poäng:** baserat på antal turer och HP som är kvar.

## Lämna in

Allt pushat till din fork, och rubrikerna längst ner i den här filen ifyllda. Skicka länken
till repot på kurswebben.

## Bedömning

Läraren tittar på fyra saker: att spelet uppfyller kraven, att du namnger mönstren du använt och var
de sitter, att Git-historiken visar att spelet växte fram kort för kort, och att koden går att läsa.
Sedan ett kort samtal om ett val du gjort i koden: inte vad du visste, utan varför du valde som du
gjorde.

---

## Vad programmet gör

Programmet körs i en loop tills användaren antingen förlorar eller avslutar. Programmet är ett spel där användaren fightar i omgångar mot fiender.

## Mönster jag använde

Mönsterkortet "inläsning", som till exempel rad 249

Kortet "standardvärdet", som i funktionen vid rad 185. Standarvärdet är mellan 1 och fiendens maximala skada, men kan ökas och minskas.

Kortet "Tills-mönstret", då spelet sitter inom loopen vid rad 339 och loopar alltid tills spelaren är död.

"Menymönstret", till exempel i funktionen vid rad 32

"Beräknaren", rad 172, 185...

"Valideraren", de flesta alternativsval, som rad 17

"Persistent lagring", separat fil (brawl_save.py)

## Mina egna idéer

Vilka kort hittade du på själv, och varför just de?

Jag delade upp de flesta delar till större grupper, sen gjorde uppgifter under de korten. Som till exempel kortet "funktioner till menyer" så har den subtaskarna fightmeny, mellanmeny, uppgraderingsmeny och affärsmeny.
Jag gjorde liknande med de andra delarna av spelet, som item hantering, skadeberäkning, affären, m.m.

## AI jag använde

AI har använts, men inget den har skrivit har direkt gått in i koden. När den har promptats har den promptats om och om igen, med till exempel pseudo kod bredvid koden eller liknande. 
Detta var i ett försök att lära mig för att använda det istället för att kopiera in det.
Ett exempel är rad 53 till rad 78. Kommentarerna, som jag forftarande skrivit, är varje rad i mer pseudo för att försöka lösa det. AIn skrev inget av det, men jag använde det jag lärde mig från det, eftersom jag hade ingen bra lösning för det jag ville ha.

## Det som var svårast

Funktioner för menyer
För bakom menyerna har du även beräkningarna som måste göras, rätt variabler som måste sättas, och det blev oftast fel om och om igen, flest logik error.

## Om jag hade mer tid

Jag är färdig innan inlämningsdatum, det jag ska kolla lite på härnäst är att playtesta för att hitta någon gömd bug eller balancea spelet.

## Varför `while` och inte `for` i kampen?

Vad är det i _problemet_, inte i koden, som avgör valet?

Skillnaden är huvusakligen om du vill att någonting ska fortsätta upprepas tills ett vilkor uppnås, eller om du vill att det ska upprepas en viss mängd gånger.
Så till exempel vid rad 56 har jag en for för att jag vill att den ska upprepa en gång för varje item, medans vid rad 88 har jag en while för att jag vill att den ska upprepas tills allting funktionen ska göra är gjord.
