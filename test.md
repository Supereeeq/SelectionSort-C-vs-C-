---
title: "Raport z porównania algorytmu Selection Sort w C# i C++"
author: "Kryptonim TiDPI: FOBOS"
date: "2026-12-15"
lang: pl-PL
---

# 1. Kryptonim TiDPI i wykonany poziom

**Kryptonim ucznia:** `FOBOS`

**Data wykonania:** 2026-12-15


# 2. Cel oraz hipoteza

Celem eksperymentu było porównanie poprawności działania oraz wydajności algorytmu sortowania przez wybieranie (*Selection Sort*) zaimplementowanego w dwóch językach programowania: C++ i C#.

Badanie miało na celu sprawdzenie, czy obie implementacje uzyskują identyczne wyniki sortowania oraz jak zmienia się czas wykonania algorytmu w zależności od liczby sortowanych elementów.

Pomiary przeprowadzono dla tablic o rozmiarach `100`, `500` i `1000` elementów. Dodatkowo uwzględniono przypadki brzegowe: pustą tablicę oraz tablicę zawierającą jeden element.

## Hipotezy badawcze

1. Obie implementacje algorytmu Selection Sort powinny poprawnie sortować wszystkie przygotowane zestawy danych.
2. Dla tych samych danych wyniki sortowania w C++ i C# powinny być identyczne.
3. Zwiększanie liczby sortowanych elementów powinno powodować wzrost czasu wykonania algorytmu.
4. Algorytm Selection Sort powinien wykazywać charakterystykę czasową zbliżoną do \(O(n^2)\).
5. Implementacja w C++ może osiągać krótsze czasy wykonania niż implementacja w C#, jednak różnice powinny być oceniane na podstawie wielu pomiarów.
6. Rodzaj danych wejściowych może wpływać na czas wykonania, ale klasyczna implementacja Selection Sort wykonuje zbliżoną liczbę porównań niezależnie od początkowego uporządkowania tablicy.


# 3. Środowisko, konfiguracja i rozmiary danych

| Element | Wartość |
| --- | --- |
| System | Windows 11 24H2 |
| Architektura | x86_64 |
| C++ | C++17 |
| Kompilator / generator | Visual Studio 2022 Community (generator CMake: Visual Studio 17 2022) |
| System budowania | CMake |
| C# | .NET 9.0 |
| Wersja .NET SDK | 10.0.101 |
| Python | 3.12.3 |
| Konfiguracja C++ | Release (`/O2` dla MSVC) |
| Konfiguracja C# | Release |
| Rozgrzewki | 5 na tablicę |
| Pomiary | 10 na tablicę |

Do automatyzacji eksperymentu wykorzystano skrypt napisany w Pythonie. Odpowiadał on za generowanie danych wejściowych, zapisanie ich do pliku `dane.txt`, kompilację obu programów, ich uruchomienie oraz sprawdzenie poprawności otrzymanych wyników.

Program C++ był konfigurowany i budowany za pomocą CMake w konfiguracji `Release`. Program C# kompilowano poleceniem `dotnet build` również w konfiguracji `Release`.

## Przygotowanie danych testowych

W eksperymencie wykorzystano tablice o trzech podstawowych rozmiarach:

- `100` elementów,
- `500` elementów,
- `1000` elementów.

Dla każdego rozmiaru przygotowano cztery rodzaje danych wejściowych:

1. **Losowe** – liczby całkowite z przedziału od `-1000` do `1000`.
2. **Rosnące** – losowo wygenerowane liczby posortowane rosnąco.
3. **Malejące** – losowo wygenerowane liczby posortowane malejąco.
4. **Z powtórzeniami** – liczby całkowite z przedziału od `-10` do `10`.

Dla każdego rodzaju danych przygotowano po 20 tablic. Oznacza to 80 tablic dla każdego rozmiaru oraz 240 podstawowych przypadków testowych.

Dodatkowo uwzględniono dwa przypadki brzegowe: pustą tablicę oraz tablicę zawierającą jeden element. Łącznie eksperyment obejmował zatem 242 tablice.

Do zapewnienia powtarzalności generowania danych wykorzystano funkcję `random.seed(42)`. Dzięki temu przy kolejnych uruchomieniach skryptu generowane są te same zestawy danych.

Wszystkie tablice zapisano w jednym pliku wejściowym, z którego korzystały obie implementacje. Pozwoliło to porównywać programy na identycznych danych.


# 4. Metodologia przeprowadzonych testów

Eksperyment przeprowadzono przy użyciu dwóch niezależnych implementacji algorytmu Selection Sort: w języku C++ oraz C#.

Oba programy korzystały z tego samego pliku wejściowego `dane.txt`, zawierającego identyczne zestawy danych. Pozwoliło to wyeliminować różnice wynikające z użycia innych danych podczas porównywania języków.

Dla każdej tablicy wykonano pięć operacji rozgrzewających, których czasy nie były uwzględniane w wynikach. Następnie przeprowadzono dziesięć właściwych pomiarów.

Przed każdym sortowaniem tworzono kopię tablicy wejściowej. Pomiar obejmował czas kopiowania danych oraz wykonania algorytmu Selection Sort. W C++ wykorzystano `std::chrono::steady_clock`, natomiast w C# klasę `Stopwatch`.

Na podstawie dziesięciu pomiarów obliczano:
- łączny czas wykonania,
- średni czas wykonania,
- medianę,
- rozrzut, czyli różnicę między najdłuższym a najkrótszym pomiarem.

Po zakończeniu sortowania sprawdzano poprawność otrzymanej tablicy. Dodatkowo skrypt Python porównywał wynik każdego programu z wynikiem referencyjnym uzyskanym przez funkcję `sorted()`.

Wszystkie pomiary wykonywano w konfiguracji `Release`.