# Klasyfikacja Nowotworów Piersi – Analiza Diagnostyczna
## Opis projektu

Celem projektu jest przewidywanie charakteru nowotworu (złośliwy lub łagodny) na podstawie cech geometrycznych jąder komórkowych. Analiza obejmuje pełną ścieżkę analizy – od wstępnej obróbki surowych danych (EDA), przez zaawansowaną wizualizację, aż po budowę i ewaluację modeli predykcyjnych.
Dane

W projekcie wykorzystano zbiór Breast Cancer Wisconsin (Diagnostic) pochodzący z bazy UCI Machine Learning Repository. Dane zawierają 569 przypadków opisanych przez 30 cech numerycznych (m.in. promień, tekstura, obwód i pole powierzchni).
## Wykorzystane technologie

  Język: Python

  Biblioteki: Pandas, NumPy, Matplotlib, Seaborn, Scikit-Learn

## Kluczowe etapy analizy

  Eksploracyjna analiza danych (EDA): Wykonanie miar statystycznych, macierzy korelacji oraz analizy rozkładów w celu zrozumienia zależności między cechami.

  Selekcja cech: Identyfikacja parametrów o najwyższej zdolności separacji klas (np. radius_mean, concave points_mean) na podstawie analizy korelacji i wykresów punktowych.

   Klasyfikacja (uczenie nadzorowane) przy użyciu trzech różnych algorytmów:

   * k-Najbliższych Sąsiadów (k-NN) - klasyfikator oparty na odległościach.

   * Naiwny Klasyfikator Bayesa (GaussianNB) - model probabilistyczny.

   * Drzewo Decyzyjne (Decision Tree) - model oparty na regułach.

## Mierzenie efektów (Metryki)
W diagnostyce medycznej sama dokładność (Accuracy) nie wystarcza. Kluczową miarą jest dla nas **Czułość** (Recall/Sensitivity), ponieważ zależy nam na minimalizacji błędu False Negative (sytuacja, gdy model uznaje osobę chorą za zdrową).
* Czułość (Recall): Jaki procent chorych został poprawnie wykryty? (Im więcej, tym bezpieczniejszy model).
* Precyzja (Precision): Jaki procent zdiagnozowanych jako chorzy faktycznie jest chorych?

## Wnioski
Cel projektu został zrealizowany – przeprowadzono pełną ścieżkę analityczną, od wstępnej obróbki surowych danych medycznych, przez ich wizualizację, aż po budowę modeli predykcyjnych.

Wykazano, że przy odpowiednim przygotowaniu danych, algorytmy uczenia maszynowego mogą stać się potężnym narzędziem wspomagającym odróżnianie zmian złośliwych od łagodnych. Ostatecznie wyłoniono model (drzewo decyzyjne), który spełnia kluczowy wymóg etyczny w medycynie: maksymalizuje bezpieczeństwo pacjenta poprzez minimalizację ryzyka przeoczenia choroby.


Projekt zrealizowany w ramach przedmiotu „Podstawy Reprezentacji i Analizy Danych” na Politechnice Warszawskiej.
