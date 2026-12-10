# Faserna

Du dokumenterar Brawl mot teknikutvecklingsprocessens sex faser, samma som vi gick igenom
tillsammans på Textäventyret. Skillnaden är att du nu gör det själv, och medan du jobbar. Skriv
datum vid det du fyller i. Det här är underlaget i teknik.

Några meningar per fas räcker. Ärliga svar är bättre än snygga: hoppade du över en fas, skriv det
och vad det ledde till.

## Identifiera behov

Vem ska spela, och vad ska spelet klara? Vad gör att någon vill spela en gång till? 

    Spelet ska klara en vanlig användare: det vill säga att inte krascha så fort någonting oväntat händer. Spelets gång kommer att vara annorlunda varje gång man spelar för att det inte ska bli alltför långtråkigt. Vem som ska spela är, tja... den som vill spela?


## Undersöka

Titta på minst ett annat spel med turer, i en terminal, på mobilen eller ett brädspel. Vad tar du
med dig, och vad gör du inte likadant?

    Mitt spel kommer att vara likt många redan tillgängliga spel. Någon attackerar/gör något, någon använder föremål, och sådant är väldigt väldigt vanligt. Tyvärr ser jag inte alltför många alternativ för att kunna göra den här uppgiften särskilt unikt (utan att överkomplicera den onödigt mycket). 

## Förslag

Hänvisa till din plan i planering.md. Vilken idé valde du bort, och varför?

    Jag skulle ha kunnat göra någonting väldigt enkelt: spelare attackerar, fiende attackerar, spelare attackerar... med kanske någon hälsobryggd. Men det skulle vara väldigt tråkigt och jag kan göra bättre, så jag tänker inte göra det. Jag skulle även kunnat försöka göra någon typ av grafik, men tänker börja med bara terminalen först och kanske testa efter för att se till att jag har nog med tid först och inte få för mycket arbete att göra.

## Konstruera

Hur växte spelet fram? Peka på några commits. Vilket kort tog längst tid?

    Jag började med den del som tog mest tid, och där större delen av spelet växte fram från: menyerna. En meny för inventory, affär, fight, boss fight, meny. I dem görs större delen av alla "beräkningar" som sedan går vidare. De tog även längst tid eftersom det blev flera mindre logikfel eller en typo och sådant.
    Ett logikfel jag kommer ihåg var så enkel att jag behövde bara indentera rad... kan ha varit 349-404 så att den var inom ett tidigare if-sats, för att innan så fick spelaren annars items, drops och liknande varje gång de valde någonting i menyn.

## Testa

Hur testade du att spelet fungerar? Vad hände när någon annan spelade det?

    Jag har testat spela det själv och testa större delen av alla funktioner, och planerar att låta någon annan testa snarligen.

## Revidera

Vad ändrade du efter att ha testat eller lärt dig något nytt? Skriv vad, när och varför.

    Det jag har ändå ändrat mest är "balanseringen" av spelet. Det vill säga saker som startvärden, ekvationer och sådant. Jag upptäckte behoven av att ändra det när jag testade spelet och ansåg att det antingen var för svårt eller för lätt. 
    Någonting nytt jag lärt mig för den här uppgiften är diktionärer, men det lärde jag mig innan jag bytte till dem och började direkt med dem. Jag villa ha dem först för att kunna göra en affär med slumpade varor som bara visar tillgängliga varor med rätt siffra. Sen har jag återanvänt den för att jag tycker de är som en bättre lista där man kan hålla värden också.
