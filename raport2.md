---
title: "Raport z porównania algorytmu Selection Sort w C# i C++"
author: "Kryptonim TiDPI: FOBOS"
date: "2026-12-15"
lang: pl-PL
poziom: "A-C"
---

# 1. Cel projektu

Celem projektu było zaimplementowanie i porównanie algorytmu sortowania przez wybieranie (Selection Sort) w dwóch językach programowania: C++ oraz C#.

Porównanie miało na celu sprawdzenie poprawności działania obu implementacji oraz ocenę ich wydajności dla tablic o różnej liczbie elementów. Testy obejmowały zarówno dane losowe, jak i tablice już posortowane, posortowane malejąco oraz zawierające liczne powtarzające się wartości.

W ramach projektu sprawdzono następujące zagadnienia:

- poprawność sortowania danych w obu językach;
- porównanie czasu wykonywania algorytmu dla różnych rozmiarów tablic;
- wpływ rodzaju danych wejściowych na uzyskiwane wyniki;
- porównanie stabilności pomiarów;
- określenie, czy wybór języka programowania ma zauważalny wpływ na czas wykonania badanego algorytmu.

# 2. Charakterystyka algorytmu

Selection Sort, czyli sortowanie przez wybieranie, jest prostym algorytmem sortowania opartym na wielokrotnym wyszukiwaniu najmniejszego elementu w nieposortowanej części tablicy.

Algorytm działa według następującego schematu:

1. Rozpoczyna od pierwszego elementu tablicy.
2. Przeszukuje pozostałą, nieposortowaną część tablicy w celu znalezienia najmniejszej wartości.
3. Zamienia znaleziony element z elementem znajdującym się na początku nieposortowanej części.
4. Przesuwa granicę części posortowanej o jedną pozycję.
5. Powtarza operację do momentu uporządkowania całej tablicy.

W obu implementacjach zastosowano ten sam sposób działania algorytmu. Dla każdego indeksu wyszukiwany jest indeks najmniejszego elementu w dalszej części tablicy, a następnie wykonywana jest zamiana elementów, jeżeli jest konieczna.

## 2.1. Złożoność obliczeniowa

Selection Sort wykonuje z góry określoną liczbę porównań, niezależnie od początkowego uporządkowania danych.

| Rodzaj złożoności | Wartość |
|---|---|
| Czasowa – najlepszy przypadek | O(n²) |
| Czasowa – średni przypadek | O(n²) |
| Czasowa – najgorszy przypadek | O(n²) |
| Pamięciowa – dodatkowa pamięć algorytmu | O(1) |

Oznacza to, że wraz ze wzrostem liczby elementów czas działania algorytmu rośnie w przybliżeniu proporcjonalnie do kwadratu liczby elementów.

Należy zaznaczyć, że złożoność pamięciowa O(1) dotyczy samego sortowania wykonywanego na przekazanej tablicy. W badanym programie przed każdym pomiarem tworzona była kopia danych, co wymagało dodatkowej pamięci proporcjonalnej do liczby elementów.

# 3. Środowisko testowe

Testy zostały przeprowadzone na tym samym komputerze i w tym samym systemie operacyjnym dla obu implementacji.

| Parametr | Wartość |
|---|---|
| System operacyjny | Windows 11 24H2 |
| Architektura | x86_64 |
| RAM | 32 GB |
| Procesor | 11 th Gen Intel Core i5-11400F 1.60GHz |
| Język C++ | C++17 |
| Generator CMake | Visual Studio 17 2022 |
| Środowisko C# | .NET 9.0 |
| Wersja SDK .NET | 10.0.101 |
| Python | 3.12.3 |
| Konfiguracja C++ | Release |
| Konfiguracja C# | Release |
| Optymalizacja C++ | `/O2` dla kompilatora MSVC |

Projekt C++ był konfigurowany i budowany za pomocą CMake. Projekt C# kompilowano poleceniem `dotnet build` z konfiguracją Release.

Warto rozróżnić wersję SDK .NET od docelowej platformy projektu: używane SDK miało wersję 10.0.101, natomiast projekt był kompilowany dla platformy .NET 9.0.

# 4. Przygotowanie danych testowych

Dane wejściowe zostały wygenerowane za pomocą skryptu napisanego w Pythonie 3.12.3. W celu zapewnienia powtarzalności zestawów danych zastosowano ziarno generatora liczb pseudolosowych o wartości `42`.

Przygotowano trzy podstawowe rozmiary tablic:

- 100 elementów;
- 500 elementów;
- 1000 elementów.

Dla każdego rozmiaru wygenerowano po 80 zestawów danych, podzielonych na cztery kategorie.

| Kategoria danych | Liczba zestawów | Charakterystyka |
|---|---:|---|
| Losowe | 20 | Liczby całkowite z zakresu od -1000 do 1000 |
| Rosnące | 20 | Losowo wygenerowane wartości uporządkowane rosnąco |
| Malejące | 20 | Losowo wygenerowane wartości uporządkowane malejąco |
| Z powtórzeniami | 20 | Wartości losowane z zakresu od -10 do 10 |

Dodatkowo przygotowano dwa przypadki brzegowe:

- pustą tablicę;
- tablicę zawierającą jeden element o wartości 42.

Łącznie przygotowano 242 zestawy danych:

| Rozmiar tablicy | Liczba zestawów |
|---|---:|
| 0 elementów | 1 |
| 1 element | 1 |
| 100 elementów | 80 |
| 500 elementów | 80 |
| 1000 elementów | 80 |
| **Łącznie** | **242** |

Wszystkie zestawy danych zapisano w pliku `dane.txt`, który był wykorzystywany jako wspólne źródło danych dla obu programów.

# 5. Metodyka pomiarów

Obie implementacje wykonywały sortowanie na tych samych zestawach danych. Dzięki temu możliwe było bezpośrednie porównanie uzyskanych wyników.

Dla każdego zestawu danych zastosowano następującą procedurę:

1. Wczytanie tablicy z pliku `dane.txt`.
2. Wykonanie pięciu operacji rozgrzewających.
3. Wykonanie dziesięciu właściwych pomiarów czasu.
4. Obliczenie łącznego czasu, średniej, mediany i rozrzutu wyników.
5. Sprawdzenie poprawności posortowanej tablicy.

W obu programach zastosowano pięć rozgrzewek oraz dziesięć właściwych pomiarów dla każdego zestawu danych.

Do pomiaru czasu wykorzystano:

- w C++ – `std::chrono::steady_clock`;
- w C# – `System.Diagnostics.Stopwatch`.

## 5.1. Zakres pomiaru

Istotnym szczegółem metodyki jest to, że pomiar obejmował nie tylko samo sortowanie, ale również utworzenie kopii tablicy.

W C++ wykonywano kopiowanie kontenera `std::vector<int>`, natomiast w C# tworzono kopię tablicy za pomocą metody `Clone()`.

Dopiero po utworzeniu kopii rozpoczynało się sortowanie. Zatrzymanie pomiaru następowało bezpośrednio po zakończeniu sortowania.

Oznacza to, że uzyskane czasy należy interpretować jako czas kopiowania danych oraz wykonania algorytmu Selection Sort, a nie jako czas samego sortowania.

Takie rozwiązanie zapewniało, że każdy pomiar rozpoczynał się od niezmienionych danych wejściowych.

## 5.2. Obliczane statystyki

Dla każdego zestawu danych programy obliczały następujące wartości:

- **Łączny czas** – suma czasów wszystkich dziesięciu pomiarów.
- **Średni czas** – średnia arytmetyczna z dziesięciu pomiarów.
- **Mediana** – wartość środkowa uporządkowanych wyników; przy dziesięciu pomiarach jest to średnia dwóch środkowych wartości.
- **Rozrzut** – różnica pomiędzy największym i najmniejszym zmierzonym czasem.

Wyniki zapisywano do plików tekstowych oraz CSV. W analizie wykorzystano udostępnione pliki tekstowe z wynikami obu programów.

# 6. Weryfikacja poprawności działania

Po zakończeniu sortowania każdy program sprawdzał, czy wynikowa tablica jest uporządkowana niemalejąco.

Dodatkowo skrypt Python porównywał otrzymane wyniki z rezultatem referencyjnego sortowania wykonanego za pomocą funkcji `sorted()`.

Weryfikacja objęła wszystkie 242 zestawy danych dla obu implementacji.

| Kryterium | C++ | C# |
|---|---:|---:|
| Liczba przetestowanych zestawów | 242 | 242 |
| Liczba poprawnie posortowanych zestawów | 242 | 242 |
| Liczba błędnych wyników | 0 | 0 |
| Skuteczność | 100% | 100% |

Wszystkie zestawy danych zostały poprawnie posortowane przez obie implementacje.

Porównanie wynikowych tablic wykazało również, że dla każdego z 242 przypadków wyniki uzyskane w C++ i C# były identyczne.

Można zatem stwierdzić, że obie implementacje realizują poprawnie założony algorytm sortowania.

# 7. Wyniki pomiarów wydajności

Do porównania wydajności wykorzystano mediany czasów uzyskane dla poszczególnych zestawów danych.

Dla każdego rozmiaru tablicy obliczono medianę z 80 median przypadków testowych. Dzięki temu pojedyncze nietypowe pomiary miały mniejszy wpływ na końcowe zestawienie niż w przypadku porównywania wyłącznie średnich czasów.

## 7.1. Porównanie median czasu wykonania

| Liczba elementów | C++ [ms] | C# [ms] |
|---:|---:|---:|
| 100 | 0,004025 | 0,007375 |
| 500 | 0,059350 | 0,084075 |
| 1000 | 0,223125 | 0,302350 |

Na podstawie uzyskanych wyników można zauważyć, że implementacja C++ osiągnęła niższe mediany czasu dla wszystkich trzech badanych rozmiarów tablic.

Największe bezwzględne czasy wystąpiły dla tablic zawierających 1000 elementów, co jest zgodne z charakterystyką algorytmu Selection Sort.

## 7.2. Porównanie rozrzutu czasów

W celu dodatkowej oceny stabilności pomiarów porównano mediany rozrzutu czasów dla poszczególnych zestawów danych.

| Liczba elementów | C++ [ms] | C# [ms] |
|---:|---:|---:|
| 100 | 0,00050 | 0,00070 |
| 500 | 0,00320 | 0,00510 |
| 1000 | 0,00965 | 0,01845 |

W badanych przypadkach mediana rozrzutu była niższa dla C++ niż dla C#.

Oznacza to, że w tym eksperymencie pomiary C++ charakteryzowały się mniejszą różnicą pomiędzy najkrótszym i najdłuższym czasem wykonania w obrębie pojedynczego zestawu danych.

Nie należy jednak utożsamiać tego wyniku z ogólną gwarancją większej stabilności języka C++. Rozrzut zależy również od obciążenia systemu, działania środowiska uruchomieniowego, alokacji pamięci i innych czynników.

# 8. Analiza wyników

## 8.1. Wpływ liczby elementów na czas sortowania

Wraz ze wzrostem liczby elementów zwiększał się czas wykonywania algorytmu w obu językach.

Dla tablicy zawierającej 100 elementów mediana wyniosła 0,004025 ms w C++ oraz 0,007375 ms w C#.

Po zwiększeniu rozmiaru tablicy do 500 elementów wartości wzrosły odpowiednio do 0,059350 ms oraz 0,084075 ms.

Dla największego badanego zestawu, zawierającego 1000 elementów, uzyskano 0,223125 ms dla C++ i 0,302350 ms dla C#.

Wyniki potwierdzają, że zwiększenie liczby elementów znacząco wpływa na czas wykonania Selection Sort. Jest to zgodne z teoretyczną złożonością czasową O(n²).

## 8.2. Porównanie C++ i C#

Dla wszystkich badanych rozmiarów tablic C++ uzyskał niższe wartości mediany czasu.

| Liczba elementów | C++ [ms] | C# [ms] | Czas C# względem C++ |
|---:|---:|---:|---:|
| 100 | 0,004025 | 0,007375 | ok. 1,83 raza |
| 500 | 0,059350 | 0,084075 | ok. 1,42 raza |
| 1000 | 0,223125 | 0,302350 | ok. 1,36 raza |

W przypadku tablicy 100-elementowej mediana C# była około 1,83 raza większa niż mediana C++.

Dla tablicy 500-elementowej różnica zmniejszyła się do około 1,42 raza, natomiast dla tablicy 1000-elementowej wyniosła około 1,36 raza.

Wyniki wskazują, że w przeprowadzonym eksperymencie implementacja C++ była szybsza. Nie oznacza to jednak, że każda implementacja C++ będzie zawsze szybsza od każdej implementacji C#. Na rezultat wpływają między innymi kompilator, optymalizacje, środowisko uruchomieniowe oraz sposób napisania programu.

## 8.3. Wpływ rodzaju danych wejściowych

W eksperymencie wykorzystano cztery rodzaje danych: losowe, rosnące, malejące oraz zawierające powtarzające się wartości.

Standardowa implementacja Selection Sort wykonuje wyszukiwanie minimum w pozostałej części tablicy niezależnie od tego, czy dane są już uporządkowane. Z tego względu liczba porównań pozostaje zbliżona dla różnych początkowych układów danych o takim samym rozmiarze.

W przypadku danych już posortowanych rosnąco algorytm nadal musi sprawdzić pozostałe elementy, aby ustalić, czy nie znajduje się wśród nich mniejsza wartość.

Podobnie tablice posortowane malejąco wymagają wykonania pełnego przeszukiwania kolejnych części tablicy.

Wartości powtarzające się nie zmieniają asymptotycznej złożoności algorytmu.

W udostępnionym zestawieniu wyników czasy zostały zagregowane dla wszystkich 80 przypadków danego rozmiaru. Nie przedstawiono osobnych median dla każdej kategorii danych, dlatego na podstawie tych zbiorczych wartości nie można jednoznacznie wskazać, który rodzaj danych był najszybszy lub najwolniejszy.

# 9. Ograniczenia eksperymentu

Podczas interpretacji wyników należy uwzględnić kilka ograniczeń przeprowadzonych testów.

1. **Pomiar obejmuje kopiowanie tablicy.** Czas obejmuje zarówno utworzenie kopii danych, jak i wykonanie algorytmu. Nie jest to więc pomiar wyłącznie operacji sortowania.

2. **Ograniczona liczba powtórzeń.** Dla każdego zestawu danych wykonano dziesięć właściwych pomiarów. Większa liczba powtórzeń mogłaby pozwolić na dokładniejszą analizę zmienności wyników.

3. **Wpływ środowiska uruchomieniowego.** C# korzysta ze środowiska .NET, natomiast C++ jest kompilowany do kodu natywnego. Różnice w działaniu tych środowisk mogą wpływać na uzyskane czasy.

4. **Bardzo krótkie czasy wykonania.** Dla małych tablic pomiary trwają zaledwie kilka mikrosekund. W takiej skali znaczenie mogą mieć narzuty związane z pomiarem czasu i działaniem systemu.

5. **Brak osobnego zestawienia według kategorii danych.** Wyniki zostały zagregowane dla wszystkich typów danych o danym rozmiarze. Nie można zatem wyciągać szczegółowych wniosków o wpływie każdego rodzaju danych na czas wykonania.

6. **Brak pełnych surowych pomiarów w analizowanych plikach.** Udostępnione pliki tekstowe zawierają statystyki dla poszczególnych przypadków, ale nie zawierają kompletnych dziesięciu indywidualnych czasów każdego pomiaru. Ogranicza to możliwość wykonania dodatkowych analiz statystycznych na poziomie pojedynczych powtórzeń.

7. **Ograniczone informacje o sprzęcie.** W dokumentacji eksperymentu nie podano dokładnego modelu procesora ani ilości pamięci RAM. Z tego powodu wyników nie należy bezpośrednio przenosić na inne konfiguracje sprzętowe.

# 10. Wnioski końcowe

Przeprowadzony eksperyment pozwolił na porównanie dwóch implementacji algorytmu Selection Sort napisanych w językach C++ i C#.

Najważniejsze wnioski:

1. **Obie implementacje działały poprawnie.** Wszystkie 242 zestawy danych zostały posortowane prawidłowo zarówno przez program C++, jak i C#.

2. **Wyniki obu programów były identyczne.** Dla każdego zestawu danych otrzymano taki sam uporządkowany ciąg wartości.

3. **C++ osiągnął krótsze czasy wykonania.** Dla wszystkich trzech rozmiarów tablic mediana czasu była niższa w implementacji C++.

4. **Większe tablice wymagały więcej czasu.** Wzrost czasu wraz z liczbą elementów jest zgodny z kwadratową złożonością czasową Selection Sort.

5. **Rozrzut pomiarów był niższy w C++.** W badanych zestawach mediana rozrzutu czasu była mniejsza dla implementacji C++.

6. **Rodzaj danych nie zmienia asymptotycznej złożoności algorytmu.** Selection Sort wykonuje podobną liczbę porównań niezależnie od początkowego uporządkowania tablicy.

Na podstawie uzyskanych wyników można stwierdzić, że w zastosowanym środowisku testowym implementacja C++ okazała się szybsza od implementacji C#.

Należy jednak pamiętać, że eksperyment dotyczył konkretnej implementacji algorytmu, określonej konfiguracji środowiska oraz niewielkich i średnich rozmiarów tablic. Nie stanowi on podstawy do stwierdzenia, że C++ jest zawsze szybszy od C# w każdym zastosowaniu.

Projekt potwierdził również, że Selection Sort jest algorytmem prostym do implementacji i poprawnym dla badanych danych, jednak jego złożoność O(n²) sprawia, że nie jest najlepszym wyborem dla bardzo dużych zbiorów danych.

# 11. Podsumowanie

Projekt umożliwił praktyczne sprawdzenie działania algorytmu Selection Sort w dwóch różnych językach programowania. Zastosowanie wspólnego generatora danych, identycznych zestawów testowych oraz porównywalnej procedury pomiarowej pozwoliło na przeprowadzenie bezpośredniego zestawienia wyników.

Obie implementacje spełniły wymagania dotyczące poprawności sortowania. Różnice ujawniły się przede wszystkim w czasie wykonania, w którym przewagę w przeprowadzonych testach uzyskał program napisany w C++.

Eksperyment pokazał również znaczenie odpowiedniego przygotowania metodyki pomiarowej. Uwzględnienie kopiowania tablicy, rozgrzewek i wielokrotnych pomiarów pozwoliło uzyskać bardziej powtarzalne warunki porównania, choć jednocześnie wskazało obszary, które można ulepszyć w kolejnych badaniach.

# 12. Użycie SI

Przy projekcie użyte zostało wsparcie sztucznej inteligencji, jednocześnie wszystkie dane oraz informacje są prawdziwe, a człowiek zawsze nadzorował i zatwierdzał pracę maszyny.