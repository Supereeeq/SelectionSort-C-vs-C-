
import random
import subprocess
from pathlib import Path

FOLDER = Path(__file__).resolve().parent

PLIK_WEJSCIOWY = FOLDER / "dane.txt"
PLIK_WYNIKOWY = FOLDER / "wyniki.txt"

PROGRAM_CSHARP = (
    FOLDER
    / "csharp"
    / "SelectionSort"
    / "bin"
    / "Debug"
    / "net9.0"
    / "SelectionSort.exe"
)

LICZBA_TABLIC = 100
MIN_ELEMENTOW = 1
MAX_ELEMENTOW = 100
MIN_WARTOSC = -1000
MAX_WARTOSC = 1000

random.seed(42)


def generuj_dane():
    tablice = []

    for i in range(LICZBA_TABLIC):
        rozmiar = random.randint(
            MIN_ELEMENTOW, MAX_ELEMENTOW
        )

        typ = i % 4

        if typ == 0:
            # Tablica losowa
            tablica = [
                random.randint(MIN_WARTOSC, MAX_WARTOSC)
                for _ in range(rozmiar)
            ]

        elif typ == 1:
            # Tablica rosnąca
            tablica = sorted([
                random.randint(MIN_WARTOSC, MAX_WARTOSC)
                for _ in range(rozmiar)
            ])

        elif typ == 2:
            # Tablica malejąca
            tablica = sorted([
                random.randint(MIN_WARTOSC, MAX_WARTOSC)
                for _ in range(rozmiar)
            ], reverse=True)

        else:
            # Tablica z powtarzającymi się liczbami
            tablica = [
                random.randint(-10, 10)
                for _ in range(rozmiar)
            ]

        tablice.append(tablica)

    return tablice


def zapisz_dane(tablice):
    with open(PLIK_WEJSCIOWY, "w") as plik:
        for tablica in tablice:
            plik.write(" ".join(map(str, tablica)) + "\n")


def uruchom_program():
    if not PROGRAM_CSHARP.exists():
        print("Nie znaleziono programu C#!")
        print(PROGRAM_CSHARP)
        return False

    print("Uruchamiam program C#...")

    try:
        subprocess.run(
            [str(PROGRAM_CSHARP)],
            cwd=PROGRAM_CSHARP.parent,
            check=True
        )

        if not PLIK_WYNIKOWY.exists():
            print("Program nie utworzył pliku wynikowego!")
            return False

        return True

    except subprocess.CalledProcessError as blad:
        print("Program C# zakończył się błędem:", blad)
        return False


def sprawdz_wyniki(tablice):
    if not PLIK_WYNIKOWY.exists():
        print("Nie znaleziono pliku wynikowego!")
        return

    with open(PLIK_WYNIKOWY, "r") as plik:
        linie = plik.readlines()

    wyniki = [
        linia.strip()[len("Wynik: "):]
        for linia in linie
        if linia.startswith("Wynik: ")
    ]

    poprawne = 0
    bledne = 0

    for i, tablica in enumerate(tablice):
        if i >= len(wyniki):
            print(f"Tablica {i + 1}: BRAK WYNIKU")
            bledne += 1
            continue

        wynik = list(map(int, wyniki[i].split(", ")))

        oczekiwany = sorted(tablica)

        if wynik == oczekiwany:
            poprawne += 1
        else:
            bledne += 1
            print(f"\nBŁĄD w tablicy {i + 1}")
            print("Przed sortowaniem:", tablica)
            print("Otrzymany wynik:", wynik)
            print("Oczekiwany wynik:", oczekiwany)

    print("\n========== PODSUMOWANIE ==========")
    print("Liczba tablic:", len(tablice))
    print("Poprawnie posortowane:", poprawne)
    print("Niepoprawne wyniki:", bledne)

    if bledne == 0:
        print("WSZYSTKIE TESTY ZAKOŃCZONE SUKCESEM!")
    else:
        print("WYKRYTO BŁĘDY SORTOWANIA!")


def main():
    print("Generowanie danych...")

    tablice = generuj_dane()

    zapisz_dane(tablice)

    print(f"Wygenerowano {len(tablice)} tablic.")
    print("Dane zapisano w:", PLIK_WEJSCIOWY)

    if uruchom_program():
        sprawdz_wyniki(tablice)


if __name__ == "__main__":
    main()
