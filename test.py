import random
import subprocess
from pathlib import Path
import shutil

FOLDER = Path(__file__).resolve().parent
PLIK_WEJSCIOWY = FOLDER / "dane.txt"

# C++
FOLDER_CPP = FOLDER / "cpp"
PLIK_CPP_SOURCE = FOLDER_CPP / "main.cpp"
PLIK_CMAKE = FOLDER_CPP / "CMakeLists.txt"
FOLDER_BUILD = FOLDER_CPP / "build"

PLIK_CPP_EXE = None

# C#
FOLDER_CSHARP = FOLDER / "csharp" / "SelectionSort"
PLIK_CSHARP = FOLDER_CSHARP / "SelectionSort.csproj"

PLIK_WYNIKOWY_CSHARP = FOLDER / "wyniki_csharp.txt"
PLIK_WYNIKOWY_CPP = FOLDER / "wyniki_cpp.txt"

PROGRAM_CSHARP = FOLDER_CSHARP / "bin" / "Release" / "net9.0" / "SelectionSort.dll"

ROZMIARY_TABLIC = [100, 500, 1000]
LICZBA_TABLIC_NA_ZESTAW = 20

MIN_WARTOSC = -1000
MAX_WARTOSC = 1000

random.seed(42)

def generuj_dane():
    tablice = []

    tablice.append([]) # test pustej tablicy
    tablice.append([42]) # test jedno elementowej tablicy

    for rozmiar in ROZMIARY_TABLIC:
        for typ in range(4):
            for i in range(LICZBA_TABLIC_NA_ZESTAW):

                if typ == 0:
                    # Losowe
                    tablica = [
                        random.randint(MIN_WARTOSC, MAX_WARTOSC)
                        for _ in range(rozmiar)
                    ]

                elif typ == 1:
                    # Rosnące
                    tablica = sorted([
                        random.randint(MIN_WARTOSC, MAX_WARTOSC)
                        for _ in range(rozmiar)
                    ])

                elif typ == 2:
                    # Malejące
                    tablica = sorted([
                        random.randint(MIN_WARTOSC, MAX_WARTOSC)
                        for _ in range(rozmiar)
                    ], reverse=True)

                else:
                    # Powtórzenia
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

def kompiluj_cpp():
    global PLIK_CPP_EXE

    print("\n========== KOMPILACJA C++ ==========")

    cmake = shutil.which("cmake")

    if cmake is None:
        print("Blad: nie znaleziono CMake!")
        print("Zainstaluj CMake i dodaj go do PATH.")
        return False

    if not PLIK_CMAKE.exists():
        print("Nie znaleziono CMakeLists.txt!")
        return False

    if not PLIK_CPP_SOURCE.exists():
        print("Nie znaleziono main.cpp!")
        return False

    try:
        print("Konfigurowanie projektu CMake...")

        subprocess.run(
            [
                cmake,
                "-S", str(FOLDER_CPP),
                "-B", str(FOLDER_BUILD),
                "-DCMAKE_BUILD_TYPE=Release"
            ],
            check=True
        )
        print("\nKompilowanie programu C++...")

        subprocess.run(
            [
                cmake,
                "--build", str(FOLDER_BUILD),
                "--config", "Release"
            ],
            check=True
        )
        pliki_exe = list(FOLDER_BUILD.rglob("SelectionSort.exe"))

        if not pliki_exe:
            print("Nie znaleziono SelectionSort.exe po kompilacji!")
            return False

        PLIK_CPP_EXE = pliki_exe[0]

        print("\nKompilacja C++ zakonczona sukcesem!")
        print("Program:", PLIK_CPP_EXE)

        return True

    except subprocess.CalledProcessError as blad:
        print("\nBlad kompilacji C++:", blad)
        return False

def uruchom_program(nazwa, program, plik_wynikowy):
    print(f"\nUruchamiam {nazwa}...")

    if plik_wynikowy.exists():
        plik_wynikowy.unlink()

    try:
        if nazwa == "C#":
            komenda = ["dotnet", str(program)]
        else:
            komenda = [str(program)]

        subprocess.run(
            komenda,
            cwd=FOLDER,
            check=True
        )

        if not plik_wynikowy.exists():
            print(f"{nazwa} nie utworzyl pliku wynikowego!")
            return False

        print(f"{nazwa} zakonczony sukcesem!")
        return True

    except (subprocess.CalledProcessError, FileNotFoundError) as blad:
        print(f"Blad uruchamiania {nazwa}:", blad)
        return False

def odczytaj_wyniki(plik):
    wyniki = []

    with open(plik, "r", encoding="utf-8") as f:
        for linia in f:
            linia = linia.strip()

            if linia.startswith("Wynik:"):
                tekst = linia[len("Wynik:"):]

                if tekst:
                    tablica = list(map(int, tekst.split(", ")))
                else:
                    tablica = []

                wyniki.append(tablica)

    return wyniki

def sprawdz_wyniki(tablice, plik, nazwa):
    if not plik.exists():
        print(f"Brak pliku wynikowego: {plik}")
        return 0, len(tablice)

    wyniki = odczytaj_wyniki(plik)

    poprawne = 0
    bledne = 0

    for i, tablica in enumerate(tablice):

        if i >= len(wyniki):
            print(f"{nazwa}: Brak wyniku dla tablicy {i + 1}")
            bledne += 1
            continue

        oczekiwany = sorted(tablica)
        otrzymany = wyniki[i]

        if otrzymany == oczekiwany:
            poprawne += 1
        else:
            bledne += 1
            print(f"\nBlad w {nazwa}, tablica {i + 1}")
            print("Oczekiwany:", oczekiwany)
            print("Otrzymany:", otrzymany)

    if len(wyniki) > len(tablice):
        bledne += len(wyniki) - len(tablice)

    return poprawne, bledne

def main():
    print("GENEROWANIE DANYCH...")

    tablice = generuj_dane()
    zapisz_dane(tablice)

    print(f"Wygenerowano {len(tablice)} tablic.")
    print("Dane zapisano w:", PLIK_WEJSCIOWY)

    # Kompilacja C#
    print("\nKOMPILACJA C# ...")

    try:
        subprocess.run(
            [
                "dotnet",
                "build",
                str(PLIK_CSHARP),
                "-c",
                "Release"
            ],
            cwd=FOLDER,
            check=True
        )
    except (subprocess.CalledProcessError, FileNotFoundError) as blad:
        print("Blad kompilacji C#:", blad)
        return

    # Kompilacja C++
    if not kompiluj_cpp():
        return

    # Uruchamianie programów
    csharp_ok = uruchom_program(
        "C#",
        PROGRAM_CSHARP,
        PLIK_WYNIKOWY_CSHARP
    )

    cpp_ok = uruchom_program(
        "C++",
        PLIK_CPP_EXE,
        PLIK_WYNIKOWY_CPP
    )

    print("\nSPRAWDZANIE WYNIKOW...")

    if csharp_ok:
        csharp_poprawne, csharp_bledne = sprawdz_wyniki(
            tablice, PLIK_WYNIKOWY_CSHARP, "C#"
        )
    else:
        csharp_poprawne, csharp_bledne = 0, len(tablice)

    if cpp_ok:
        cpp_poprawne, cpp_bledne = sprawdz_wyniki(
            tablice, PLIK_WYNIKOWY_CPP, "C++"
        )
    else:
        cpp_poprawne, cpp_bledne = 0, len(tablice)

    print("\n========== PODSUMOWANIE ==========")

    print("\nC#:")
    print("Poprawne:", csharp_poprawne)
    print("Bledne:", csharp_bledne)

    print("\nC++:")
    print("Poprawne:", cpp_poprawne)
    print("Bledne:", cpp_bledne)

    if csharp_ok and cpp_ok:
        if csharp_bledne == 0 and cpp_bledne == 0:
            print("\nWSZYSTKIE TESTY ZAKONCZONE SUKCESEM!")
        else:
            print("\nWYKRYTO BLEDY SORTOWANIA!")
    else:
        print("\nNIE WSZYSTKIE PROGRAMY ZOSTALY URUCHOMIONE!")

    print("\nPliki wynikowe:")
    print(PLIK_WYNIKOWY_CSHARP)
    print(PLIK_WYNIKOWY_CPP)

if __name__ == "__main__":
    main()
