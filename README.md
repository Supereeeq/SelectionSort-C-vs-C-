# Porównanie C++ i C#

## Instrukcja obsługi:
``` python test.py```

## Wymagane zależności: 
- [Cmake](https://cmake.org/download/)

## Generowanie raportu PDF

Raport został przygotowany w formacie Markdown, a następnie przekonwertowany do PDF za pomocą Pandoc i silnika XeLaTeX.

Wymagane narzędzia:
- Pandoc
- MiKTeX z XeLaTeX

Polecenie eksportu, uruchamiane w katalogu zawierającym plik `raport.md`:

```cmd
pandoc raport.md -o raport.pdf --pdf-engine=xelatex --resource-path=. -V lang=pl-PL -V mainfont="Arial" -V geometry:margin=2.5cm -V fontsize=11pt --toc
```

Plik wynikowy: `raport.pdf`.