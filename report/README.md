# Rytm wypożyczeń rowerów w Waszyngtonie

**3 292 679 wypożyczeń** · Capital Bikeshare · 2011–2012

[Raport PDF](raport.pdf) · [Notebook z wynikami](../analiza.ipynb)

Od poniedziałku do piątku najwięcej wypożyczeń przypada na **17:00**, a w soboty i niedziele na **13:00**. Największy ruch występuje we wtorki o 17:00, średnio 549 wypożyczeń.

![Mapa cieplna tygodnia. W dni robocze widać dwa szczyty, a w weekend jeden szeroki szczyt w środku dnia.](../figures/tydzien.png)

*Liczby pokazują najwyższą średnią dla każdego dnia tygodnia. Porównanie pomija święta.*

## Kto i kiedy wypożycza rowery?

W dni robocze zarejestrowani mają dwa wyraźne szczyty, **o 8:00 i 17:00**. U okazjonalnych ruch rośnie aż do 17:00. W weekendy niemal **49% wypożyczeń okazjonalnych** przypada na godziny od 12:00 do 16:59.

![Godzinowe udziały wypożyczeń. W weekendy zarejestrowani osiągają maksimum w południe, a okazjonalni o 14:00.](../figures/profile.png)

*Każda linia przedstawia 100% wypożyczeń jednej grupy w danym typie dnia.*

## Jak zmieniają się poranki w weekend?

Między 7:00 a 9:59 mediana liczby wypożyczeń w weekend jest **o 28% wyższa** u okazjonalnych i **o 76% niższa** u zarejestrowanych niż w dni robocze.

![Mediana wypożyczeń rano. U zarejestrowanych spada z 924,5 do 223,5, a u okazjonalnych rośnie z 60 do 77.](../figures/mediany.png)

*Porównanie obejmuje 496 poranków roboczych i 210 weekendowych. Każdy panel ma własną skalę.*

<details>
<summary><strong>Kompletność danych i godziny szczytu</strong></summary>

| Grupa | Dzień | Szczyt | Udział godziny szczytu |
| --- | --- | ---: | ---: |
| Zarejestrowani | Roboczy | 17:00 | 11,75% |
| Zarejestrowani | Weekend | 12:00 | 8,21% |
| Okazjonalni | Roboczy | 17:00 | 9,36% |
| Okazjonalni | Weekend | 14:00 | 10,21% |

W zbiorze jest 17 379 obserwacji godzinowych i 165 luk. Po ograniczeniu porównania do 443 pełnych dni roboczych i 195 pełnych dni weekendowych godziny szczytu pozostały takie same. Największa zmiana udziału wyniosła 0,0653 punktu procentowego.

</details>

Dane opracował Hadi Fanaee-T (2013) · [UCI Bike Sharing Dataset](https://doi.org/10.24432/C5W894) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
