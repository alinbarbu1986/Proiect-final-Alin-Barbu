import sqlite3

# numele bazei de date
DB_NAME = "echipamente.db"

# creare tabel
def init_db():
    conn = sqlite3.connect(DB_NAME) # conectare/creare fisier
    cursor = conn.cursor() #obiect cursor pentru executii
    cursor.execute("""     
        CREATE TABLE IF NOT EXISTS echipamente (
            id TEXT PRIMARY KEY,
            tip TEXT,
            marca TEXT,
            model TEXT,
            stare TEXT,
            extra_info TEXT
        )
    """)
    conn.commit()   # salveaza modificarile in memorie
    conn.close()   # inchide conexiunea

# functia pentru adaugare echipamente
def adauga_echipament(id, tip, marca, model, stare, extra_info):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO echipamente (id, tip, marca, model, stare, extra_info)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (id, tip, marca, model, stare, extra_info))
    conn.commit()
    conn.close()

# functia pentru afisarea tuturor echipamentelor
def get_all_echipamente():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM echipamente ORDER BY tip")
    echipamente = cursor.fetchall()
    conn.close()
    return echipamente

#functia pentru stergerea echipamentelor
def sterge_echipament(id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM echipamente WHERE id = ?", (id,))
    conn.commit()
    conn.close()

# functie pentru modificarea starii echipamentelor: disponibil, alocat sau defect
def update_stare_echipament(id, stare_noua):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("UPDATE echipamente SET stare = ? WHERE id = ?", (stare_noua, id))
    conn.commit()
    conn.close()

#functie pentru cautare dupa id
def get_echipament_by_id(id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM echipamente WHERE id = ?", (id,))
    rezultat = cursor.fetchone()
    conn.close()
    return rezultat