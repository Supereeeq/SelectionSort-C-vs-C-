#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <string>
#include <algorithm>
#include <chrono>
#include <iomanip>
#include <filesystem>
#include <algorithm>

using namespace std;
using namespace chrono;
namespace fs = filesystem;

const int LICZBA_ROZGRZEWEK = 5;
const int LICZBA_POMIAROW = 10;

// Selection Sort
void SelectionSort(vector<int>& liczby)
{
    for (int i = 0; i < (int)liczby.size() - 1; i++)
    {
        int minIndex = i;

        for (int j = i + 1; j < (int)liczby.size(); j++)
        {
            if (liczby[j] < liczby[minIndex])
            {
                minIndex = j;
            }
        }

        if (minIndex != i)
        {
            swap(liczby[i], liczby[minIndex]);
        }
    }
}

bool CzyPosortowana(const vector<int>& liczby)
{
    for (int i = 0; i < (int)liczby.size() - 1; i++)
    {
        if (liczby[i] > liczby[i + 1])
        {
            return false;
        }
    }

    return true;
}

vector<int> WczytajTablice(const string& wiersz)
{
    vector<int> liczby;
    string token;

    for (char znak : wiersz)
    {
        if (znak == ',' || znak == ';' || znak == '\t')
        {
            token += ' ';
        }
        else
        {
            token += znak;
        }
    }

    stringstream ss(token);
    int liczba;

    while (ss >> liczba)
    {
        liczby.push_back(liczba);
    }

    return liczby;
}

int main()
{
    // Szukanie dane.txt w katalogu bieżącym
    // i jego katalogach nadrzędnych
    fs::path folder = fs::current_path();

    while (!fs::exists(folder / "dane.txt"))
    {
        if (folder == folder.root_path())
        {
            cout << "Nie znaleziono pliku dane.txt!" << endl;
            return 1;
        }

        folder = folder.parent_path();
    }

    fs::path plikWejsciowy = folder / "dane.txt";
    fs::path plikWynikowy = folder / "wyniki_cpp.txt";
    fs::path plikCSV = folder / "wyniki_cpp.csv";

    cout << "Plik wejsciowy: " << plikWejsciowy << endl;

    ifstream wejscie(plikWejsciowy);

    if (!wejscie.is_open())
    {
        cout << "Nie mozna otworzyc pliku dane.txt!" << endl;
        return 1;
    }

    ofstream zapis(plikWynikowy);
    ofstream zapisCSV(plikCSV);

    if (!zapis.is_open() || !zapisCSV.is_open())
    {
        cout << "Nie mozna utworzyc plikow wynikowych!" << endl;
        return 1;
    }

        zapisCSV << "Numer tablicy;"
            << "Liczba elementow;"
            << "Wynik;"
            << "Sortowanie poprawne;"
            << "Łączny czas sortowania (ms);"
            << "Sredni czas sortowania (ms);"
            << "Mediana (ms);"
            << "Rozrzut (ms)"
            << endl;

    string wiersz;
    int numerTablicy = 1;

    while (getline(wejscie, wiersz))
    {

        vector<int> liczby = WczytajTablice(wiersz);

        // Rozgrzewka - wyniki nie są mierzone
        for (int i = 0; i < LICZBA_ROZGRZEWEK; i++)
        {
            vector<int> kopia = liczby;
            SelectionSort(kopia);
        }

        // Właściwe pomiary
        double sumaCzasow = 0.0;
        vector<double> czasy;

        for (int i = 0; i < LICZBA_POMIAROW; i++)
        {
            auto start = steady_clock::now();

            vector<int> kopia = liczby;

            SelectionSort(kopia);

            auto koniec = steady_clock::now();

            duration<double, milli> czas = koniec - start;

            sumaCzasow += czas.count();
            czasy.push_back(czas.count());
        }

        double sredniCzas = sumaCzasow / LICZBA_POMIAROW;

        sort(czasy.begin(), czasy.end());

        double mediana;

        if (czasy.size() % 2 == 0)
        {
            mediana = (czasy[czasy.size() / 2 - 1] +
                    czasy[czasy.size() / 2]) / 2.0;
        }
        else
        {
            mediana = czasy[czasy.size() / 2];
        }

        double rozrzut = czasy.back() - czasy.front();

        vector<int> posortowane = liczby;
        SelectionSort(posortowane);

        bool poprawna = CzyPosortowana(posortowane);

        zapis << "Tablica nr " << numerTablicy << endl;
        zapis << "Liczba elementow: " << liczby.size() << endl;

        zapis << "Wynik: ";

        for (size_t i = 0; i < posortowane.size(); i++)
        {
            if (i > 0)
                zapis << ", ";

            zapis << posortowane[i];
        }

        zapis << endl;

        zapis << "Sortowanie poprawne: "
              << (poprawna ? "TAK" : "NIE") << endl;

        zapis << fixed << setprecision(6);

        zapis << "Łączny czas sortowania: "
              << sumaCzasow << " ms" << endl;

        zapis << "Sredni czas sortowania: "
              << sredniCzas << " ms" << endl;

        zapis << "Mediana czasu sortowania: "
              << mediana << " ms" << endl;

        zapis << "Rozrzut czasow sortowania: "
              << rozrzut << " ms" << endl;

        zapis << endl;

        zapisCSV << numerTablicy << ";";
        zapisCSV << liczby.size() << ";";

        zapisCSV << "\"";

        for (size_t i = 0; i < posortowane.size(); i++)
        {
            if (i > 0)
                zapisCSV << ", ";

            zapisCSV << posortowane[i];
        }

        zapisCSV << "\";";

        zapisCSV << (poprawna ? "TAK" : "NIE") << ";";

        zapisCSV << fixed << setprecision(6)
                 << sumaCzasow << ";"
                 << sredniCzas << ";"
                 << mediana << ";"
                 << rozrzut << endl;

        numerTablicy++;
    }

    wejscie.close();
    zapis.close();

    cout << "\nSortowanie C++ zakonczone!" << endl;
    cout << "Wyniki zapisano w: "
         << plikWynikowy << endl;

    return 0;
}
