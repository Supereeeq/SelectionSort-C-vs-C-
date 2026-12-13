using System;
using System.IO;
using System.Linq;
using System.Diagnostics;
using System.Globalization;

class Program
{
    const int LICZBA_ROZGRZEWEK = 5;

    const int LICZBA_POMIAROW = 10;

    static void SelectionSort(int[] liczby)
    {
        for (int i = 0; i < liczby.Length - 1; i++)
        {
            int minIndex = i;

            for (int j = i + 1; j < liczby.Length; j++)
            {
                if (liczby[j] < liczby[minIndex])
                {
                    minIndex = j;
                }
            }

            if (minIndex != i)
            {
                int temp = liczby[i];
                liczby[i] = liczby[minIndex];
                liczby[minIndex] = temp;
            }
        }
    }

    static bool CzyPosortowana(int[] liczby)
    {
        for (int i = 0; i < liczby.Length - 1; i++)
        {
            if (liczby[i] > liczby[i + 1])
            {
                return false;
            }
        }

        return true;
    }

    static void Main()
    {
        CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
        CultureInfo.CurrentUICulture = CultureInfo.InvariantCulture;

        
        string folder = AppDomain.CurrentDomain.BaseDirectory;

        while (folder != null && !File.Exists(Path.Combine(folder, "dane.txt")))
        {
            folder = Directory.GetParent(folder)?.FullName;
        }

        if (folder == null)
        {
            Console.WriteLine("Nie znaleziono pliku dane.txt!");
            return;
        }

        string plikWejsciowy = Path.Combine(folder, "dane.txt");
        string plikWynikowy = Path.Combine(folder, "wyniki_csharp.txt");
        string plikCsv = Path.Combine(folder, "wyniki_csharp.csv");

        Console.WriteLine("Plik wejściowy: " + plikWejsciowy);
        Console.WriteLine("Plik wynikowy: " + plikWynikowy);


        try
        {
            string[] wiersze = File.ReadAllLines(plikWejsciowy);

            using (StreamWriter zapisTxt = new StreamWriter(plikWynikowy))
            using (StreamWriter zapisCsv = new StreamWriter(plikCsv))
            {
                int numerTablicy = 1;

                zapisCsv.WriteLine("Numer tablicy;Liczba elementow;Wynik;Sortowanie poprawne;Łączny czas sortowania (ms);Sredni czas sortowania (ms);Mediana (ms);Rozrzut");

                foreach (string wiersz in wiersze)
                {
                    int[] liczby;
                    if (string.IsNullOrWhiteSpace(wiersz))
                    {
                        liczby = Array.Empty<int>();
                    }
                    else
                    {
                        liczby = wiersz
                            .Split(new char[] { ' ', '\t', ',', ';' })
                                //    StringSplitOptions.RemoveEmptyEntries)
                            .Select(int.Parse)
                            .ToArray();
                    }

                    // Rozgrzewka - wyniki nie są mierzone
                    for (int i = 0; i < LICZBA_ROZGRZEWEK; i++)
                    {
                        int[] kopia = (int[])liczby.Clone();
                        SelectionSort(kopia);
                    }

                    double sumaCzasow = 0;
                    List<double> czasy = new List<double>();

                    for (int i = 0; i < LICZBA_POMIAROW; i++)
                    {
                        Stopwatch stoper = Stopwatch.StartNew();
                        
                        int[] kopia = (int[])liczby.Clone();

                        SelectionSort(kopia);

                        stoper.Stop();

                        double czas = stoper.Elapsed.TotalMilliseconds;
                        sumaCzasow += czas;
                        czasy.Add(czas);
                    }

                    double sredniCzas = sumaCzasow / LICZBA_POMIAROW;
                    czasy.Sort();

                    double mediana;

                    if (czasy.Count % 2 == 0)
                    {
                        mediana = (czasy[czasy.Count / 2 - 1] +
                                czasy[czasy.Count / 2]) / 2.0;
                    }
                    else
                    {
                        mediana = czasy[czasy.Count / 2];
                    }

                    double rozrzut = czasy[czasy.Count - 1] - czasy[0];


                    int[] posortowane = (int[])liczby.Clone();
                    SelectionSort(posortowane);

                    bool poprawna = CzyPosortowana(posortowane);

                    zapisTxt.WriteLine("Tablica nr " + numerTablicy);
                    zapisTxt.WriteLine("Liczba elementow: " + liczby.Length);
                    zapisTxt.WriteLine("Wynik: " +
                        string.Join(", ", posortowane));
                    zapisTxt.WriteLine("Sortowanie poprawne: " +
                        (poprawna ? "TAK" : "NIE"));
                    zapisTxt.WriteLine("Łączny czas sortowania: " +
                        sumaCzasow.ToString("F6") + " ms");
                    zapisTxt.WriteLine("Sredni czas sortowania: " +
                        sredniCzas.ToString("F6") + " ms");
                    zapisTxt.WriteLine("Mediana czasu sortowania: " +
                        mediana.ToString("F6") + " ms");
                    zapisTxt.WriteLine("Rozrzut czasow sortowania: " +
                        rozrzut.ToString("F6") + " ms");
                    zapisTxt.WriteLine();

                    zapisCsv.WriteLine(
                        numerTablicy + ";" +
                        liczby.Length + ";" +
                        "\"" + string.Join(", ", posortowane) + "\";" +
                        (poprawna ? "TAK" : "NIE") + ";" +
                        sumaCzasow.ToString("F6") + ";" +
                        sredniCzas.ToString("F6") + ";" +
                        mediana.ToString("F6") + ";" +
                        rozrzut.ToString("F6")
                    );

                    numerTablicy++;
                }
            }

            Console.WriteLine("\nSortowanie zakonczone!");
            Console.WriteLine("Wyniki zapisano w pliku: " + plikWynikowy);
        }
        catch (FileNotFoundException)
        {
            Console.WriteLine("Nie znaleziono pliku dane.txt!");
        }
        catch (FormatException)
        {
            Console.WriteLine("Blad: plik zawiera nieprawidlowe dane!");
        }
        catch (Exception ex)
        {
            Console.WriteLine("Wystapil blad: " + ex.Message);
        }
    }
}
