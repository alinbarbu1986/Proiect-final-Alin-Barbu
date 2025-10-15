# importam modulele pentru flask
from flask import Flask, request, redirect, url_for, render_template, session, send_file
from models import Laptop, Monitor, Casti, Mouse
import db
import pandas as pd
import io

#cream instanta aplicatiei Flask si dam calea fisierului SQLite in care se va salva baza de date
app = Flask(__name__)
db.init_db()

app.secret_key = "super_secret"  # cheia pentru sesiuni

# stabilim 2 useri si parole pentru testarea aplicatiei fiecare cu drepturi diferite. Userii sunt stocati intr-un dictionar sub forma cheie,valoare
users = {
    "admin": {"password": "admin", "role": "Administrator"},
    "user": {"password": "user", "role": "Utilizator"},
}

# definim ruta de login
@app.route("/login", methods=["GET", "POST"]) # ruta accepta cereri GET (pentru afisare) si POST (pentru procesare)
def login():
    if request.method == "POST":  # daca formularul a fost trimis: extragem din formular username-ul si parola
        username = request.form["username"]
        password = request.form["password"]

        # Folosim USERS global
        if username in users and users[username]["password"] == password: # verificam daca există username-ul în dicționar și parola furnizată se potrivește cu cea stocată
            session["username"] = username  # salvam username in sesiune dupa ce a reusit autentificarea
            session["role"] = users[username]["role"] # salvam si rolul in sesiune (admin sau user)
            return redirect(url_for("index")) # redirectionam utilizatorul catre pafina principala
        else:
            return "Date de autentificare incorecte!" # altfel, avem mesajul de date incorecte

    return render_template("login.html") # reda template-ul index.html

# definim ruta principala
@app.route("/")
def index():
    if "username" not in session: #ca si metoda de protectie: daca nu avem cheia de protectie "username" in sesiune inseamna ca utilizatorul nu este logat
        # si se face redirect catre pagina de login
        return redirect(url_for("login"))

    echipamente = db.get_all_echipamente() # apelam functia din db.py care returneaza toate echipamentele din BD si le reda in pagina principalal
    return render_template("index.html", echipamente=echipamente, titlu="Toate echipamentele")

# definim ruta de fitrare dupa tip
@app.route("/filter/<tip>")
def filter_tip(tip):
    echipamente = [e for e in db.get_all_echipamente() if e[1].lower() == tip.lower()] #comprehension pentru pastrarea elementelor din db ale caror colana e[1] este aceeasi cu tipul
    return render_template("index.html", echipamente=echipamente, titlu=f"Echipamente {tip}")

# definim ruta de adaugare echipamente
@app.route("/adauga", methods=["GET", "POST"]) #folosim metodele GET si POST pentru afisare resurse si creare resurse noi
def adauga():
    if request.method == "POST":
        tip = request.form["tip"]
        id = request.form["id"]
        marca = request.form["marca"]
        model = request.form["model"]
        extra = request.form["extra"]
# in functia de adaugare , daca folosim functia de creare (POST) , o sa fie preluate toate campurile completate in formular

        # === Verificare ID duplicat ===
        existent = db.get_echipament_by_id(id)
        if existent:
            # Dacă ID-ul există deja, reafișăm pagina cu mesaj de eroare
            return render_template(
                "adauga.html",
                error=f"Eroare: ID-ul {id} există deja în baza de date!"
            )

        # Instanțiere obiect: construim obiectul corespunzător tipului (folosim clasele OOP in models.py)
        if tip == "Laptop":
            obj = Laptop(marca, model, id, extra)
        elif tip == "Monitor":
            obj = Monitor(marca, model, id, extra)
        elif tip == "Casti":
            obj = Casti(marca, model, id, extra)
        elif tip == "Mouse":
            obj = Mouse(marca, model, id, extra)
        else:
            return "Tip necunoscut"
        # in functie de ce optiune alegem dintre cele 4 disponibile, se va crea cate un obiect folosind clasele din models.py

        db.adauga_echipament(id, tip, marca, model, obj.stare, obj.descriere()) #Apelam funcția din db.py care insereaza echipamentul in baza de date
        return redirect(url_for('index'))

    return render_template("adauga.html")

# definim ruta de stergere echipamente
@app.route("/sterge/<id>")
def sterge(id):
    db.sterge_echipament(id) #Apelam funcția din db.py care sterge inregistrarea cu acel id
    return redirect(url_for('index'))

# definim ruta de modificare echipamente
@app.route("/modifica/<id>", methods=["GET", "POST"]) #folosim metodele GET si POST pentru citire si suprascriere
def modifica(id):
    echip = db.get_echipament_by_id(id) # preluam di BD echipamentul cu ID-ul respectiv
    if not echip:
        return "Echipament inexistent" # daca nu gaseste nimic afiseaza acest mesaj

    if request.method == "POST": #daca metoda este POST , preluam noua stare a echipamentului din formularul modificat de user si actualizam in BD
        noua_stare = request.form["stare"]
        db.update_stare_echipament(id, noua_stare)
        return redirect(url_for("index"))

    return render_template("modifica.html", echip=echip)

# definim ruta de logout
@app.route("/logout")
def logout():
    session.clear() # goleste toate datele din sesiune si delogheaza utilizatorul
    return redirect(url_for("login")) # redirectioneaza la pagina de Login

# definim ruta pentru lista de utilizatori (accesibila doar pentru admin)
@app.route("/users")
def users_page():
    # Verificăm dacă e logat și e admin (daca e logat ca user va fi intotdeauna directionat catre pagina principala)
    if session.get("username") != "admin":
        return redirect(url_for("index"))

    # Lista statică de utilizatori
    user_list = [
        {"username": "admin", "role": "Administrator"},
        {"username": "user", "role": "Utilizator"},
    ]

    return render_template("users.html", users=user_list)

# definim ruta de export cu pandas
@app.route("/export")
def export_excel():
    # Verifica dacă esti logat
    if "username" not in session:
        return redirect(url_for("login"))

    # Permite export doar pentru admin
    if session.get("username") != "admin":
        return "⛔ Acces interzis! Doar adminul poate exporta datele."

    # Ia toate echipamentele din DB
    echipamente = db.get_all_echipamente()

    if not echipamente:
        return "Nu există echipamente de exportat!"

    # Creaza DataFrame pentru export
    df = pd.DataFrame(echipamente, columns=["ID", "Tip", "Marcă", "Model", "Stare", "Descriere"])

    # Scrie fisierul Excel in memorie
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Echipamente")

    output.seek(0)

    # Trimite fișierul către browser
    return send_file(
        output,
        as_attachment=True,
        download_name="echipamente_it.xlsx",
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


if __name__ == "__main__": #codul din acest bloc ruleaza doar daca scriptul este executat direct , nu si cand e importat ca modul
    app.run(debug=True) #lanseaza serverul de dezvoltare Flask pe localhost: 5000
    #debug=True activeaza reload automat la schimbarea codului si debugger web cu trace daca apare o eroare
