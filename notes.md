## Leira PixelFX beta 1.7.69

- Panel administratora (Ustawienia → administrator): dodano przycisk „Usuń trwale dla wszystkich”, który jednym kliknięciem usuwa na stałe efekty z Twojego kosza (Ustawienia → Biblioteka → usunięte) u wszystkich użytkowników – razem z ich wariantami koloru/żywiołu. Lista zapisywana jest w features.json wyłącznie przy użyciu lokalnego tokenu GitHuba administratora (leira.ghToken), a po zapisaniu kosz automatycznie się czyści. Pozostałe 940 kafelków (NEW: 181) i poprawki z beta-1.7.68 bez zmian.

- Admin panel (Settings → administrator): added a “Permanently delete for everyone” button that permanently removes effects in your trash (Settings → Library → removed) for all users in one click – including their color/element variants. The list is saved to features.json exclusively using the admin’s local-only GitHub token (leira.ghToken), and local trash is cleared automatically on success. All 940 tiles (NEW: 181) and fixes from beta-1.7.68 remain unchanged.

## Leira PixelFX beta 1.7.68

- Usunięto na stałe z programu 482 efekty, które były w koszu (Ustawienia → Biblioteka → usunięte) – znikają u wszystkich użytkowników, nie tylko z listy kosza. Jeśli usunięty kafelek miał warianty koloru lub żywiołu, znikają razem z nim także wszystkie jego warianty. Liczba kafelków: 1422 → 940 (nowe kafelki z plakietką NEW: 554 → 181). Pozostałe efekty, foldery, postacie i poprawki z poprzednich wersji testowych są bez zmian.

- Permanently removed 482 effects that were in the trash (Settings → Library → removed) from the program – they are gone for all users, not just from the trash list. If a removed tile had color or element variants, all of its variants are removed with it. Tiles: 1422 → 940 (new tiles with the NEW badge: 554 → 181). All remaining effects, folders, characters and fixes from the previous test versions are unchanged.

## Leira PixelFX beta 1.7.67

- Naprawione animacje skilli klas: usuwanie podbiegania z 1.7.65 było za szerokie i w 51 skillach zmieniało też własny ruch postaci (doskoki, szarże w powidokach, teleporty, podejścia i kroki w trakcie skilla), przez co np. Wojownik Ki · Szarża Ki stał od początku przy manekinie zamiast ładować aurę w miejscu startu i dopiero potem doskoczyć. Teraz znika tylko ogólne podbieganie przed skillem i odskok po nim, a cały ruch i efekty samego skilla są takie jak w oryginale. Warianty koloru i żywiołu: całe rodziny tych samych efektów w różnych kolorach lub żywiołach (np. Linia kolców, Rozbłysk trafienia, Wybuch, Seria wybuchów – po 12 wariantów, także złote i niebieskie ki) są teraz jednym kafelkiem z opcją „wariant koloru / żywioł” w parametrach, która działa w podglądzie i w eksporcie. Doszło też 6 cynobrowych wersji skilli Malarza tuszu (Karp, Motyle, Cięcie kaligrafii, Ensō, Pieczęć hanko, Bambusowy gaj) jako wariant w kafelku skilla. Nowe kafelki: 994 → 554, wszystkie kafelki: 1862 → 1422.

- Class skill animations fixed: the run-in removal from 1.7.65 was too broad and in 51 skills also changed the character's own movement (lunges, afterimage charges, teleports, steps during the skill), so e.g. Ki Fighter · Ki Charge stood right at the dummy from the start instead of charging its aura at the starting spot and dashing in afterwards. Now only the generic run-in before the skill and the hop back after it are removed; all movement and effects of the skill itself are exactly as authored. Color and element variants: whole families of the same effect in different colors or elements (e.g. Spike Line, Hit Flash, Explosion, Explosion Chain – 12 variants each, including golden and blue ki) are now one tile with a “color / element variant” option in the parameters, which works in the preview and the export. The 6 vermilion versions of Ink Painter skills (Ink Carp, Ink Butterflies, Calligraphy Slash, Ensō, Hanko Seal, Bamboo Grove) are now a variant inside the skill tile. New tiles: 994 → 554, all tiles: 1862 → 1422.

## Leira PixelFX beta 1.7.66

- Foldery uporządkowane: 32 nowe foldery z 1.7.64 scalone z Twoimi dotychczasowymi folderami według rodzaju efektu (ataki wręcz, ataki dystansowe, ataki magiczne, wybuchy i trafienia, leczenie i wzmocnienia, tarcze i obrona, statusy i klątwy, pułapki, ruchy postaci, otoczenie, pogoda). Zostały tylko dwa nowe foldery: „zwierzęta i potwory” oraz „tusz i kaligrafia”. Skille klas są nadal w zakładce Postać.
- Warianty koloru: 50 efektów, które są tym samym efektem tylko w innym kolorze (złote i niebieskie ki, tusz i cynober, Krok Cienia / Krwawy Krok, Błysk Gromu / Złoty Przeskok), to teraz jeden kafelek. Kolor wybierasz w parametrach efektu opcją „wariant koloru” – działa w podglądzie i w eksporcie. Liczba kafelków spadła z 1912 do 1862.

- Folders tidied: the 32 new folders from 1.7.64 were merged into your existing folders by effect type (melee attacks, ranged attacks, magic attacks, explosions and impacts, healing and buffs, shields and defense, statuses and curses, traps, character movement, environment, weather). Only two new folders remain: “animals and monsters” and “ink and calligraphy”. Class skills are still in the Character tab.
- Color variants: 50 effects that are the same effect in another color (golden and blue ki, ink and vermilion, Shadow Step / Blood Step, Thunder Flash / Golden Blink) are now one tile each. Pick the color with the “color variant” option in the effect parameters – it applies to the preview and the export. Tiles went from 1912 to 1862.

## Leira PixelFX beta 1.7.65

- Nowe efekty Leira: 240 skilli żywiołów, zwierząt i drzew oraz PixelForge – 9 klas postaci (155 skilli) i 649 efektów z przełącznikiem kamery Bok / Z góry / Skos. Razem 1044 nowych efektów z ikoną L i licencją Leira.
- Wszystkie nowe efekty są w folderze „Nowe” i mają plakietkę NEW.
- Postacie PixelForge stoją od początku na właściwej pozycji – bez podbiegania, podchodzenia, doskoków i odskoku na końcu.
- Podglądy z postacią mają podłoże jak reszta Twoich podglądów (w kamerach Z góry i Skos kamienną posadzkę).
- Manekin to Twój manekin Leira; znika razem z postacią, a efekty bez postaci nie mają manekina.
- Usunięto 159 efektów bez postaci, które są już pokazane w skillach klas.
- Eksport ZIP / PNG zapisuje tylko sam efekt – bez tła, postaci i manekina.
- Rycerz, Mag i Łucznik z PixelForge zostały usunięte – zostają Twoje lepsze postacie. Nowe klasy (Wojownik, Wojownik Ki, Samuraj, Rewolwerowiec, Paladyn, Malarz tuszu) są w zakładce Postać i na liście wyglądów postaci.
- Klasy: rycerz, wojownik, samuraj, paladyn, rewolwerowiec, łucznik, mag, wojownik ki, malarz tuszu – każda w osobnym folderze w sekcji Leira.
- Nowa opcja „kamera” w edytorze efektu: Bok / Z góry / Skos (izometria). Eksport ZIP i arkusz PNG renderują wybraną kamerę.
- Nazwy przetłumaczone na 8 języków. Ikona L i plik LICENSE.txt z licencją Leira w każdym eksporcie.

New Leira effects: 240 element, creature and tree skills plus PixelForge – 9 character classes (155 skills) and 649 effects with a Side / Top / Diagonal camera switch. 1044 new effects in total, with the L icon and the Leira license.
- All new effects are in the “New” folder and carry the NEW badge.
- PixelForge characters start in the right spot – no run-up, walk-up, dash-in or hop back at the end.
- Previews with a character have the same ground as your other previews (a stone floor in the Top and Diagonal cameras).
- The dummy is your Leira dummy; it hides together with the character, and effects without a character have no dummy.
- Removed 159 character-less effects that are already shown in class skills.
- ZIP / PNG export saves only the effect – no background, character or dummy.
- The PixelForge Knight, Mage and Archer were removed – your own better characters stay. The new classes (Warrior, Ki Fighter, Samurai, Gunslinger, Paladin, Ink Painter) are in the Character tab and in the character look list.

Test dla administratora. Bez automatycznej publikacji dla wszystkich.
