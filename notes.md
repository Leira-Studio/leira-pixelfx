# Leira PixelFX beta 1.7.72

- **Poprawka „koloru efektu” (paleta, odcień, przebarwienie) dla nowych umiejętności klasowych:** zmiana palety lub koloru efektu działa teraz wyłącznie na piksele samego efektu (np. Ki Fighter · Ki Wave i pozostałe umiejętności klasowe pfc-*).
  - Postać, manekin oraz tło (w tym podłoga w kamerze z góry i izometrycznej) zachowują swoje oryginalne kolory, zgodnie z opisem w panelu.
  - Przeniesiono filtr LzRC z etapu kopiowania gotowej klatki (A → M) bezpośrednio do warstwy rysowania efektu (In.draw / pi.put, pi.add, pi.blendPx), dzięki czemu nakładane aury i płomienie nadal przyjmują nową paletę, a postać i manekin pozostają nietknięte.
  - Eksport ZIP/PNG (sam efekt na przezroczystości) nadal poprawnie stosuje wybraną paletę, odcień i przebarwienie.
