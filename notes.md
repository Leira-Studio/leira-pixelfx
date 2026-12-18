# Leira PixelFX beta 1.7.71

- **Poprawka widoku Biblioteki przy przełączaniu zakładek:** naprawiono chwilowe skurczenie podłogi w kafelkach i scenach Biblioteki po powrocie z zakładki **Postać** lub innych zakładek.
  - `ResizeObserver` kafelków ignoruje teraz zdarzenia, gdy Biblioteka jest ukryta (`C1 !== "lib"`) lub ma zerowy rozmiar (`0×0`), dzięki czemu nie nadpisuje płócien awaryjnymi proporcjami `6/5`.
  - `LPXPreview.load()` również pomija inicjalizację przy ukrytym rozmiarze `0×0` i czeka na gotowy układ.
  - Przy powrocie do Biblioteki (`lc("lib")`) uruchamia się synchroniczne wyrównanie proporcji (`LPXPreview.syncLayout()`) przed pierwszą klatką, więc podłoga jest od razu rysowana poprawnie (również po zmianie rozmiaru okna na innej zakładce).
