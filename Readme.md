Sistem de gestiune a echipamentelor IT - o aplicatie care tine gestiunea echipamentelor IT dintr-o firma unde utilizatorul poate fi de doua feluri cu drepturi diferite precum admin sau user, iar ei pot face urmatoarele actiuni ale echipamentelor:

1. Utilizatorul acceseaza pagina de login unde introduce credentialele
2. Utilizatorul intra in pagina principala si i se afiseaza meniul in functie de drepturi: admin sau user
3. Adminul poate vizualiza toate echipamentele, poate adauga un echipament nou (se insereaza in DB), poate sterge/edita un echipament, poate vizualiza lista de utilizatori ai aplicatie, si poate face export in Excel al echipamentelor
4. Userul poate vizualiza toate echipamentele, poate adauga un echipament nou (se insereaza in DB), poate sterge/edita un echipament
5. Echipamentele sunt impartite pe tipuri in meniu
6. Sistemul afiseaza status actualizat in timp real



Tehnologii folosite
Python 3 - Limbaj de programare
Flask - Framework web
SQLite3 - Bază de date locală
HTML/CSS - Interfață utilizator
OOP - Arhitectură backend





📦 Structura proiectului

├── app.py                  # Fișier principal Flask

├── db.py                   # Operații cu baza de date SQLite

├── models.py               # Clase OOP pentru echipamente

├── README.md               # Documentația proiectului

├── requirements.txt        # Biblioteci Python necesare

├── echipamente.db  	      # Baza de date SQLite

└── templates/              # Interfața web (HTML - Jinja2)

&nbsp;   ├── base.html

&nbsp;   ├── login.html

&nbsp;   ├── index.html

&nbsp;   ├── lista.html

&nbsp;   ├── modifica.html

&nbsp;   ├── users.html

&nbsp;   ├── adauga.html

└── static/                 # CSS, JS, imagini

&nbsp;   └── style.css





Mod de utilizare

1. Deschide aplicația în browser

2\. Click pe "Adaugă echipament"

3\. Completează formularul:

&nbsp;- Tip echipament

&nbsp;- Marca

&nbsp;- Model

&nbsp;- ID echipament (sa fie unic)

&nbsp;- Informații suplimentare

4\. Echipamentul va fi salvat în baza de date și afișat pe prima pagină.





Instalare dependinte : scriem urmatoarele comenzi in terminal:

* Instalare Pandas - pip install pandas openpyxl



Pornire aplicatie:

Accesează aplicația în browser la adresa: http://127.0.0.1:5000



Incarcare in git:

git clone https://github.com/user/proiect-gestiune-it.git

cd proiect-gestiune-it





Aplicatie create de Alin Constantin BARBU / 2025

