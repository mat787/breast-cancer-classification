# Klasyfikacja Nowotworów Piersi 

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/release/python-3100/)

Projekt uczenia maszynowego, którego celem jest klasyfikacja nowotworów piersi (złośliwy vs łagodny) na podstawie danych klinicznych. Główny nacisk położono na optymalizację modelu pod kątem minimalizacji błędów krytycznych z perspektywy medycznej (False Negatives).

## O Projekcie

Repozytorium prezentuje ewolucję projektu analitycznego – od eksploracyjnego skryptu zrealizowanego w zespole, po zrefaktoryzowany, ustrukturyzowany pipeline.

Celem refaktoryzacji było:
*   **Separacja logiki:** Wydzielenie kodu do przetwarzania danych, modelowania i wizualizacji do dedykowanych modułów.
*   **Poprawa czytelności:** Uczynienie notatnika analitycznego zwięzłym raportem z wyników, a nie miejscem na cały kod.
*   **Re-ewaluacja modeli:** Ponowna ocena klasyfikatorów z jasnym kryterium biznesowym – maksymalizacją metryki **Recall (Czułość)**.

## Stos Technologiczny
*   **Język:** Python 3.10+
*   **Analiza Danych:** Pandas, NumPy
*   **Uczenie Maszynowe:** Scikit-Learn
*   **Wizualizacja:** Matplotlib, Seaborn
*   **Narzędzia:** Jupyter Notebook

## Struktura Projektu
Projekt został zorganizowany w sposób modułowy, aby oddzielić logikę od prezentacji wyników:
```
breast-cancer-classification/
├── data/
│   └── data.csv              # Surowe dane
├── notebooks/
│   └── final_analysis.ipynb # Notatnik z analizą i wizualizacją wyników
├── src/
│   ├── data_processing.py    # Moduł do wczytywania i czyszczenia danych
├── .gitignore
└── requirements.txt          
```



## Analiza i Wyniki

### 1. Eksploracyjna Analiza Danych (EDA)
Analiza wykazała silną korelację między wieloma cechami geometrycznymi a diagnozą. Na tej podstawie do modelowania wybrano dwie cechy o wysokim potencjale separacji klas: `radius_mean` oraz `concave points_mean`.

### 2. Modelowanie i Ewaluacja
Porównano trzy algorytmy klasyfikacyjne: **k-NN**, **Naiwny Bayes** oraz **Drzewo Decyzyjne**.

**Kluczowa metryka:** W diagnostyce medycznej priorytetem jest unikanie sytuacji, w której chory pacjent jest błędnie klasyfikowany jako zdrowy. Dlatego głównym celem była maksymalizacja **Czułości (Recall)**.

### 3. Wnioski
**Drzewo Decyzyjne** okazało się modelem o najlepszym profilu dla tego problemu. Osiągnęło **100% czułości (Recall)** na zbiorze testowym, co oznacza, że **prawidłowo zidentyfikowało wszystkie przypadki złośliwe**, minimalizując ryzyko błędu krytycznego. Mimo nieco niższej ogólnej dokładności (Accuracy) w porównaniu do innych modeli, jego zdolność do maksymalizacji bezpieczeństwa pacjenta czyni go optymalnym wyborem.



