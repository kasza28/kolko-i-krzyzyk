# ❌⭕ Kółko i Krzyżyk (Tic Tac Toe)

Gra w kółko i krzyżyk napisana w Pythonie z użyciem biblioteki pygame.

---

## 🎮 Funkcje

- Tryb 2 graczy (PvP)
- Tryb gry vs komputer (AI)
- Menu startowe
- Wykrywanie zwycięzcy i remisu
- Animacja konfetti 🎉
- Dźwięk wygranej 🎵

---

## 🧠 Zasady gry

- Plansza ma rozmiar 3x3
- Gracze stawiają na zmianę:
  - ❌ X
  - ⭕ O
- Wygrywa osoba, która ustawi 3 w linii:
  - poziomo
  - pionowo
  - po skosie

---

## 🤖 AI (komputer)

- Komputer gra jako O
- Wybiera losowe wolne pole
- Prosty algorytm (random)

---

## 🔊 Dźwięk

Po wygranej:
- odtwarzana jest krótka melodia generowana w programie

---

## 🎉 Efekty

Po wygranej:
- wyświetlany jest wynik
- pojawia się konfetti
- gra kończy się ekranem końcowym

---

## 🎮 Sterowanie

- Kliknięcie myszą → ruch gracza
- Klawisz `R` → powrót do menu

---

## 📦 Wymagania

Zainstaluj biblioteki:

```bash
pip install pygame numpy
```

---

## ▶️ Uruchomienie

1. Otwórz terminal w folderze projektu

2. Zainstaluj biblioteki (jeśli jeszcze nie masz)

3. Uruchom grę:

```bash
python tic_tac_toe.py
```
