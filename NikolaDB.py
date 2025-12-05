import pyodbc
import pandas as pd
import matplotlib.pyplot as plt

# konekcija na SQL Server
conn = pyodbc.connect(
    "Driver={ODBC Driver 17 for SQL Server};"
    "Server=localhost;"   # npr. localhost\SQLEXPRESS
    "Database=NikolaDB;"    # npr. moja_liga
    "Trusted_Connection=yes;"
)

# biraš igrača po ID ili imenu
# ako hoćeš po imenu, zameni query dole
igrac_id = int(input("Unesi ID igrača: "))

# povlačenje podataka iz statistika_utakmica
query = f"""
SELECT su.id_utakmice, su.poeni, su.id_igraca
FROM statistika_utakmica su
JOIN osobe o ON su.id_igraca = o.ID
WHERE o.ID = {igrac_id}
ORDER BY su.id_utakmice;
"""

df = pd.read_sql(query, conn)
conn.close()

# crtanje grafikona
plt.figure(figsize=(8,5))
plt.plot(df['id_utakmice'], df['poeni'], marker='o', linestyle='-', color='b')
plt.title(f"Poeni po meču za igrača {igrac_id}")
plt.xlabel("ID utakmice")
plt.ylabel("Poeni")
plt.grid(True)
plt.show()