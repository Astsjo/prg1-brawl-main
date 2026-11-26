## [Fixar under process (fram till 26/11/2026)] – [Små problem som inte kräver egen del]

**Vad gick fel:**
Dessa fel var oftast saker som en typo eller en liten logik error. Det kan vara saker som, en jag minns behövde bara flyttas en rad till höger.

**Varför:**
Om vi tar förra exemplet, vad som hände var att när ett alternativ i huvudmenyn valdes och när funktionen avslutades så kördes koden för den första kampen igen för att fienden redan var död, vilket då gav spelaren resurser de inte borde ha fått.

**Hur jag löste det:**
Jag flyttade in första kampen med en rad så att den var i en if-sats sen tidigare.

**Vad jag skulle göra annorlunda:**
Problem som dem här går inte att göra alltför mycket annorlunda åt, eftersom man kommer att göra små misstag eller missa vissa grejer då och då.

**AI (om du frågade):**
[Prompten, vad AI föreslog, vad du ändrade och vad AI missade]