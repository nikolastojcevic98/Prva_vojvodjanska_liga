import pyodbc
import pandas as pd

# konekcija na SQL Server
conn = pyodbc.connect(
    "Driver={ODBC Driver 17 for SQL Server};"
    "Server=localhost;"   # npr. localhost\SQLEXPRESS
    "Database=NikolaDB;"    # npr. moja_liga
    "Trusted_Connection=yes;"
)

def prikazi_tabelu(query, naziv):
    df = pd.read_sql(query, conn)
    print(f"\nTabela: {naziv}")
    print(df)

# 1. osobe
prikazi_tabelu("SELECT * FROM osobe;", "osobe")

# 2. klubovi
prikazi_tabelu("SELECT * FROM klubovi;", "klubovi")

# 3. utakmica
prikazi_tabelu("SELECT * FROM utakmica;", "utakmica")

# 4. statistika_utakmica
prikazi_tabelu("SELECT * FROM statistika_utakmica;", "statistika_utakmica")

# 5. statistika sortirano po poeni od najviše ka najmanje
prikazi_tabelu("SELECT * FROM statistika ORDER BY poeni DESC;",
               "statistika (sortirano po poeni)")

# 6. plasman sortirano po pobede, bodovi, razlika setova
prikazi_tabelu("""
SELECT 
    k.naziv AS klub,
    p.pobede,
    p.porazi,
    p.osvojeni_setovi,
    p.izgubljeni_setovi,
    p.broj_bodova,
    (p.osvojeni_setovi - p.izgubljeni_setovi) AS set_razlika
FROM plasman p
JOIN klubovi k ON p.id_kluba = k.id
ORDER BY 
    p.pobede DESC,
    p.broj_bodova DESC,
    (p.osvojeni_setovi - p.izgubljeni_setovi) DESC;
""", "plasman (ligaška tabela)")

conn.close()