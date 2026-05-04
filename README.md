<div align="center">

# 🍋 Little Lemon

### Authentische mediterrane Küche — frisch, leidenschaftlich, unvergesslich.

![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.x-092E20?style=for-the-badge&logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django_REST_Framework-red?style=for-the-badge&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

</div>

---

## Über das Projekt

**Little Lemon** ist eine vollständige Restaurantanwendung mit eigenem Backend (Django REST API) und einem maßgeschneiderten HTML/CSS/JS-Frontend. Gäste können die Speisekarte ohne Login einsehen und Tische reservieren. Nach der Registrierung können Gerichte in den Warenkorb gelegt und bestellt werden — wahlweise mit Lieferung oder Selbstabholung. Ein separates Staff-Portal ermöglicht Managern und dem Liefer-Team die vollständige Verwaltung von Bestellungen und Reservierungen.

---

## Screenshots

<table>
  <tr>
    <td align="center"><strong>Startseite</strong></td>
    <td align="center"><strong>Home</strong></td>
  </tr>
  <tr>
    <td><img src="Screenshots/Startscreen.png" alt="Startscreen" width="100%"/></td>
    <td><img src="Screenshots/Home.png" alt="Home" width="100%"/></td>
  </tr>
  <tr>
    <td align="center"><strong>Speisekarte</strong></td>
    <td align="center"><strong>Tischreservierung</strong></td>
  </tr>
  <tr>
    <td><img src="Screenshots/Menu.png" alt="Speisekarte" width="100%"/></td>
    <td><img src="Screenshots/Reservation.png" alt="Reservierung" width="100%"/></td>
  </tr>
  <tr>
    <td align="center"><strong>Login</strong></td>
    <td align="center"><strong>Registrierung</strong></td>
  </tr>
  <tr>
    <td><img src="Screenshots/Login.png" alt="Login" width="100%"/></td>
    <td><img src="Screenshots/Registration.png" alt="Registrierung" width="100%"/></td>
  </tr>
  <tr>
    <td align="center"><strong>Warenkorb – Abholung mit Rabatt</strong></td>
    <td align="center"><strong>Warenkorb – Kostenlose Lieferung</strong></td>
  </tr>
  <tr>
    <td><img src="Screenshots/Cart_1.png" alt="Warenkorb Abholung" width="100%"/></td>
    <td><img src="Screenshots/Cart_2.png" alt="Warenkorb Lieferung" width="100%"/></td>
  </tr>
  <tr>
    <td align="center" colspan="2"><strong>Staff-Dashboard</strong></td>
  </tr>
  <tr>
    <td colspan="2" align="center"><img src="Screenshots/Staff.png" alt="Staff Dashboard" width="50%"/></td>
  </tr>
</table>

---

## Features

### Für Gäste (ohne Login)
- Komplette Speisekarte einsehen — gefiltert nach Kategorien (Vorspeisen, Hauptgänge, Desserts, Vegane Speisen)
- Tisch online reservieren mit Echtzeit-Verfügbarkeitsprüfung
- Konto registrieren

### Für eingeloggte Kunden
- Gerichte in den Warenkorb legen — gleiches Gericht mehrfach hinzufügbar (Menge wird erhöht)
- Warenkorb bearbeiten: Menge per `+` / `−` anpassen, einzelne Gerichte mit Bestätigung entfernen
- **Lieferung oder Selbstabholung** wählen:
  - 🚚 **Lieferung:** Liefergebühr €2,30 — entfällt automatisch ab einem Warenwert von €50,00 (rot durchgestrichen)
  - 🏪 **Abholung:** Keine Liefergebühr + **5 % Selbstabholer-Rabatt** (grün ausgewiesen, vom Gesamtpreis abgezogen)
- Live-Fortschrittsanzeige bis zur kostenlosen Lieferung im Warenkorb-Banner
- **Cart-Gesamtsumme live in der Navbar** — aktualisiert sich sofort beim Hinzufügen oder Entfernen von Gerichten
- Bestellungen aufgeben und den eigenen Bestellverlauf einsehen
- Eigene Reservierungen verwalten

### Staff-Portal (`/staff/`)
- **Manager & Admin:** Alle Bestellungen und Reservierungen einsehen, filtern und exportieren (PDF), Delivery Crew zuweisen, Reservierungsstatus verwalten
- **Delivery Crew:** Zugewiesene Bestellungen einsehen und Lieferstatus aktualisieren
- Bestellungen sind nach 3 Stunden gesperrt (unveränderbar)

### REST API
- Token-basierte Authentifizierung (Djoser)
- Rollenbasierte Zugriffssteuerung (Admin / Manager / Delivery Crew / Customer)
- Paginierung, Filterung, Sortierung
- Throttling für anonyme und authentifizierte Anfragen

---

## Tech Stack

| Bereich | Technologie |
|---|---|
| Backend | Django 5, Django REST Framework |
| Authentifizierung | Token Auth (Djoser) |
| Datenbank | SQLite |
| Frontend | HTML5, CSS3, Bootstrap 5, JavaScript (Vanilla) |
| Abhängigkeiten | Pipenv |

---

## Installation & Setup

### Voraussetzungen
- Python 3.x
- Pipenv

### Schritte

```bash
# 1. Repository klonen
git clone <repo-url>
cd LittleLemon

# 2. Abhängigkeiten installieren
pipenv install

# 3. Datenbankmigrationen durchführen
pipenv run python manage.py migrate

# 4. Testdaten laden (optional)
pipenv run python manage.py loaddata Testdaten/initial.json

# 5. Server starten
pipenv run python manage.py runserver
```

Anschließend die App im Browser öffnen: **http://127.0.0.1:8000/**

> **Im lokalen Netzwerk erreichbar** (z. B. für andere Geräte im WLAN):
> ```bash
> pipenv run python manage.py runserver 0.0.0.0:8000
> ```
> Dann unter `http://<deine-lokale-IP>:8000/` erreichbar.

---

## Benutzerrollen & Zugangsdaten (Testdaten)

> Die Testdaten werden mit `loaddata Testdaten/initial.json` geladen.

| Rolle | Benutzername | Passwort | Portal |
|---|---|---|---|
| Superuser / Admin | `Steven` | `Admin1234!` | `/admin/` |
| Manager | `manager1` | `Admin1234!` | `/staff/` |
| Delivery Crew | `delivery1` | `Admin1234!` | `/staff/` |
| Kunde (Beispiel) | `anna_mueller` | `Customer1234!` | `/` |

> 21 weitere Kundenaccounts sind enthalten — alle mit dem Passwort `Customer1234!`

---

## Testdaten-Übersicht

| Datensatz | Anzahl |
|---|---|
| Kategorien | 4 (Vorspeisen, Hauptgänge, Desserts, Vegane Speisen) |
| Menü-Items | 40 |
| Bestellungen | ~45 |
| Reservierungen | ~30 |
| Benutzer gesamt | 25 |

---

## API-Endpunkte

### Auth (Djoser)
| Methode | Endpunkt | Beschreibung |
|---|---|---|
| `POST` | `/auth/users/` | Registrierung |
| `POST` | `/auth/token/login/` | Login → Token |
| `POST` | `/auth/token/logout/` | Logout |

### Speisekarte (öffentlich)
| Methode | Endpunkt | Beschreibung |
|---|---|---|
| `GET` | `/api/categories` | Alle Kategorien |
| `GET` | `/api/menu-items` | Alle Speisen (Filter: `category`, `featured`, `search`, `ordering`, `perpage`, `page`) |
| `GET` | `/api/menu-items/<id>` | Einzelnes Gericht |

### Warenkorb & Bestellungen (Auth erforderlich)
| Methode | Endpunkt | Beschreibung |
|---|---|---|
| `GET/POST/DELETE` | `/api/cart/menu-items` | Warenkorb abrufen / Gericht hinzufügen (Menge erhöhen) / leeren |
| `PATCH` | `/api/cart/menu-items/<id>` | Menge eines einzelnen Gerichts ändern |
| `DELETE` | `/api/cart/menu-items/<id>` | Einzelnes Gericht entfernen |
| `GET/POST` | `/api/orders` | Bestellungen abrufen / aufgeben |
| `GET/PATCH/DELETE` | `/api/orders/<id>` | Einzelne Bestellung |

### Reservierungen
| Methode | Endpunkt | Beschreibung |
|---|---|---|
| `POST` | `/api/reservations` | Reservierung erstellen (ohne Login möglich) |
| `GET` | `/api/reservations/available-seats` | Freie Plätze prüfen |

### Verwaltung (Manager / Admin)
| Methode | Endpunkt | Beschreibung |
|---|---|---|
| `GET/POST` | `/api/groups/manager/users` | Manager verwalten |
| `GET/POST` | `/api/groups/delivery-crew/users` | Delivery Crew verwalten |

---

## Projektstruktur

```
LittleLemon/
├── Frontend/               # Kunden-Frontend (HTML/CSS/JS)
│   ├── index.html
│   ├── menu.html
│   ├── reservation.html
│   ├── login.html
│   ├── register.html
│   ├── cart.html
│   ├── orders.html
│   └── Bilder/             # Speisekartenbilder
├── Frontend_Staff/         # Staff-Portal
│   ├── staff_dashboard.html
│   └── staff_login.html
├── LittleLemon/            # Django-Projektkonfiguration
│   ├── settings.py
│   └── urls.py
├── LittleLemonAPI/         # REST API App
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   └── migrations/
├── Screenshots/            # App-Screenshots
├── Testdaten/              # Fixtures & Dokumentation
├── manage.py
└── Pipfile
```

---

<div align="center">
  <sub>Made with passion — Fresh Food · Big Heart 🍋</sub>
</div>
