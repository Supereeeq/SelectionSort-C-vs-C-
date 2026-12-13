using System;
using System.IO;
using System.Linq;
using System.Diagnostics;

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

        Console.WriteLine("Plik wejściowy: " + plikWejsciowy);
        Console.WriteLine("Plik wynikowy: " + plikWynikowy);


        try
        {
            string[] wiersze = File.ReadAllLines(plikWejsciowy);

            using (StreamWriter zapis = new StreamWriter(plikWynikowy))
            {
                int numerTablicy = 1;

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

                    for (int i = 0; i < LICZBA_POMIAROW; i++)
                    {
                        int[] kopia = (int[])liczby.Clone();

                        Stopwatch stoper = Stopwatch.StartNew();

                        SelectionSort(kopia);

                        stoper.Stop();

                        sumaCzasow += stoper.Elapsed.TotalMilliseconds;
                    }

                    double sredniCzas =
                        sumaCzasow / LICZBA_POMIAROW;

                    int[] posortowane = (int[])liczby.Clone();
                    SelectionSort(posortowane);

                    bool poprawna = CzyPosortowana(posortowane);

                    zapis.WriteLine("Tablica nr " + numerTablicy);
                    zapis.WriteLine("Liczba elementow: " + liczby.Length);
                    zapis.WriteLine("Wynik: " +
                        string.Join(", ", posortowane));
                    zapis.WriteLine("Sortowanie poprawne: " +
                        (poprawna ? "TAK" : "NIE"));
                    zapis.WriteLine("Sredni czas sortowania: " +
                        sredniCzas.ToString("F6") + " ms");
                    zapis.WriteLine();

                    // Console.WriteLine(
                    //     $"Tablica {numerTablicy}: {liczby.Length} elementow | " +
                    //     $"Sredni czas: {sredniCzas:F6} ms"
                    // );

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
