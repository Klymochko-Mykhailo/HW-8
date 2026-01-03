
# Завдання 2

import sqlite3
conn = sqlite3.connect("FruitBasket.sl3", 5)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Fruits (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Назва_фрукта TEXT,
    Колір TEXT
)
""")

fruits = [
    ("Яблуко", "Червоне"),
    ("Банан", "Жовтий"),
    ("Апельсин", "Помаранчевий")
]

cursor.executemany(
    "INSERT INTO Fruits (Назва_фрукта, Колір) VALUES (?, ?)",
    fruits
)

cursor.execute("""
UPDATE Fruits
SET Колір = 'Зелене'
WHERE Назва_фрукта = 'Яблуко'
""")

print("Жовті фрукти:")
cursor.execute("""
SELECT * FROM Fruits
WHERE Колір = 'Жовтий'
""")
for row in cursor.fetchall():
    print(row)

print("\nУсі фрукти:")
cursor.execute("SELECT * FROM Fruits")
for row in cursor.fetchall():
    print(row)

conn.commit()
conn.close()