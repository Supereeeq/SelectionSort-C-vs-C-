# Projekt 03: Wybierz minimum

**Języki:** C++ / C#

## Zadanie

Posortujcie liczby całkowite rosnąco metodą wybierania. Za każdym razem znajdujecie najmniejszą liczbę w jeszcze nieuporządkowanej części i ustawiacie ją na jej początku. Dzięki temu uporządkowany fragment po lewej rośnie o jeden element.

### Jak działa algorytm

1. Zacznijcie od pozycji `0`. Przyjmijcie, że element na tej pozycji jest dotychczasowym minimum, i zapamiętajcie jego indeks.
2. Sprawdźcie wszystkie następne elementy. Gdy znajdziecie wartość mniejszą od zapamiętanego minimum, zapamiętajcie jej indeks. Przy równości niczego nie zmieniajcie — pozostanie pierwsze minimum.
3. Dopiero po sprawdzeniu całej pozostałej części zamieńcie element z bieżącej pozycji z odnalezionym minimum. Jeśli to ta sama pozycja, nie wykonujcie zamiany.
4. Przejdźcie o jedną pozycję w prawo i powtórzcie szukanie minimum w pozostałym fragmencie.
5. Zakończcie, gdy pozostanie najwyżej jeden element. Pusta i jednoelementowa tablica nie wymagają pracy.

### Przykład krok po kroku

Dla `[4, 2, 3]`:

1. Na pozycji `0` kandydatem na minimum jest `4`. Po sprawdzeniu `2` zmieniacie kandydata na `2`; sprawdzenie `3` już go nie zmienia.
2. Zamieniacie `4` z `2`: `[2, 4, 3]`. Liczba `2` pozostaje na swoim miejscu do końca sortowania.
3. W części `[4, 3]` minimum to `3`. Zamiana daje `[2, 3, 4]`.
4. Ostatnia liczba jest już na właściwym miejscu. Zauważcie: zamiana następuje po znalezieniu minimum, a nie po każdym porównaniu.

## Dane i przypadki testowe

Tablice losowe, rosnące, malejące i z powtórzeniami. Sprawdźcie również pustą tablicę i jeden element.

## Benchmark

- Zaimplementujcie opisany algorytm w obu językach, bez zastępowania go gotową funkcją biblioteczną. Porównajcie czas dla co najmniej trzech różnych liczb elementów i wymienionych wariantów, używając tych samych danych.
- Skrypt ma automatycznie uruchamiać wielokrotne próby i zapisywać czasy do CSV. Mierzcie sam algorytm wraz z utworzeniem wyniku, bez wczytywania danych i zapisu plików. Sprawdzajcie wynik poza pomiarem; odrzucajcie błędne próby.
- Przed każdą próbą przygotujcie poza pomiarem świeżą kopię danych do sortowania.
- W C# przed pomiarem wykonajcie niemierzone wywołania algorytmu w tym samym procesie (rozgrzewkę).
- Porównajcie mediany i rozrzut czasów; podajcie jednostki oraz liczbę powtórzeń.

## Definition of Done — co dostarczacie

- [ ] Kod obu implementacji i automatycznego benchmarku oraz krótką instrukcję uruchomienia.
- [ ] Dane lub generator pozwalający je odtworzyć, testy z oczekiwanymi wynikami i surowe czasy w CSV.
- [ ] Raport MD: metoda pomiaru, sprzęt i wersje narzędzi, wyniki, wykresy i wnioski. Obrazy w podkatalogu, połączone ścieżkami względnymi.
- [ ] Zgodny z MD, profesjonalnie złożony PDF przez Pandoc, bez uciętej treści i artefaktów wydruku z przeglądarki, wraz z poleceniem eksportu. **Jakość PDF jest jednym z kryteriów dobrej oceny.**
