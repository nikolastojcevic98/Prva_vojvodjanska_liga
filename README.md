# 🏐 Sportska liga baza i Python prikaz

## 📌 Opis projekta
Ovaj projekat predstavlja **mini ligu** u kojoj svaki klub igra sa svakim.  
Na osnovu rezultata utakmica i poena igrača, generisane su:
- Statistike svih igrača (ukupni poeni, način postizanja poena, procenti poena iz napada, servisa…)
- Krajnja tabela **plasman** sa rangiranjem klubova po pravilima OSS/FIVB
- Vizuelni prikazi u Pythonu (grafikon poena igrača po mečevima, sortirane tabele)

Projekat kombinuje:
- **Microsoft SQL Server** za bazu podataka
- **SQL upite** za kreiranje i manipulaciju tabelama
- **Python skripte** za prikaz i analizu podataka

---

## 📂 Struktura baze
Tabele u bazi:
- **klubovi** – lista klubova
- **osobe** – igrači svih klubova
- **utakmica** – rezultati mečeva (svako sa svakim)
- **statistika_utakmica** – detaljna statistika po igraču na svakoj utakmici
- **statistika** – agregirana statistika igrača (poeni, procenti poena po tipu)
- **plasman** – rangiranje klubova po pobedama, bodovima i razlici setova

---

## 📊 Vizualizacija
- **Statistika igrača** sortirana po broju poena
- **Plasman klubova** sortiran po broju pobeda, zatim bodova, pa razlici setova
- **Grafikon poena igrača** po mečevima (linijski grafikon u Pythonu)

---

## 🚀 Pokretanje
1. Kreiraj bazu u **SQL Serveru** i izvrši skripte iz foldera `sql/`.
2. Instaliraj potrebne Python pakete:
   ```bash
   pip install pyodbc pandas matplotlib
3. Pokreni Python skripte iz foldera python/:
   python NikolaDB.py
   python dbbb.py

---

## 🎯 Cilj
Projekat omogućava:
- Jednostavno kreiranje i manipulaciju sportskom ligom
- Analizu statistike igrača i klubova
- Vizuelni prikaz rezultata kroz Python grafike
- Prostor za dalje proširenje i manipulaciju podacima
