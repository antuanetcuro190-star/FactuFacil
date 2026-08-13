import sqlite3

conn = sqlite3.connect('instance/factufacil.db')
c = conn.cursor()

# List tables
c.execute("SELECT name FROM sqlite_master WHERE type='table'")
print("Tablas:")
for row in c.fetchall():
    print(f"  - {row[0]}")

# Count users by table name 
c.execute("SELECT COUNT(*) FROM user WHERE id IN (1, 2)")
print(f"\nUsuarios (user table): {c.fetchone()[0]} con IDs 1 o 2")

# Show details
c.execute("SELECT id, email FROM user WHERE id IN (1, 2)")
for row in c.fetchall():
    print(f"  User {row[0]}: {row[1]}")

# Show comprobantes count by user for today
import datetime
today = datetime.date.today()
year = today.year
month = f"{today.month:02d}"
print(f"\nComprobantes por usuario en {year}-{month}:")
c.execute("""
    SELECT usuario_id, COUNT(*) as cnt 
    FROM comprobante 
    WHERE strftime('%Y', emitido_en) = ? AND strftime('%m', emitido_en) = ?
    GROUP BY usuario_id
""", (year, month))
for row in c.fetchall():
    print(f"  Usuario {row[0]}: {row[1]}")

conn.close()
