# fgas-client-manager

Client management desktop app for refrigeration and HVAC companies, built with Python, Tkinter and MySQL.
Project for UC00618 – CINEL.

## Context

Companies that install and maintain refrigeration and air-conditioning equipment manage many client
sites, usually grouped by zone. This app is the foundation for that: a list of client establishments
(name, address, city, zone) that can be loaded, edited, saved and removed.

The long-term goal is to grow it into a compliance tool for fluorinated gases (F-gas): equipment per
site, leak-check schedules and interventions. That is **not** part of the UC deliverable and will be
built after the course version is delivered.

## Features

- [x] Database connection module
- [ ] Main window with a `Treeview` and a vertical scrollbar
- [ ] **Load data from DB** – import the CSV only if the table is empty, otherwise just display the data
- [ ] **Clear** – empty the `Treeview`
- [ ] **Remove client** – delete the selected client from the `Treeview` and the database
- [ ] **Update data** – edit the selected client and refresh the `Treeview`
- [ ] **Save data** – persist the changes to the database and refresh the `Treeview`

## Tech stack

- Python 3
- Tkinter / `ttk.Treeview`
- MySQL, via `mysql-connector-python`

## Database

Database `turma35`, table `cliente`:

| Column      | Description               |
|-------------|---------------------------|
| `id`        | Primary key, auto-increment |
| `nome`      | Client name               |
| `morada`    | Address                   |
| `localidade`| City                      |
| `zona`      | Zone                      |

CSV import format (semicolon-separated):

```
nome;morada;localidade;zona
```

The CSV file is not versioned (see `.gitignore`).

## Getting started

```bash
git clone https://github.com/alvaroteixeiramonteiro-dev/fgas-client-manager.git
cd fgas-client-manager
python -m venv .venv
.venv\Scripts\activate
pip install mysql-connector-python
```

Make sure MySQL is running and the `turma35` database exists. The connection settings are in
`ligacao.py`.

The app entry point (`main.py`) is not available yet.

## Roadmap

1. UC00618 deliverable (the features above)
2. F-gas module: equipment per site, CO2-equivalent calculation, leak-check scheduling, intervention log
3. Pressure equipment module: inspection calendar per equipment
4. Commercial version

## Commit convention

Commits follow [Conventional Commits](https://www.conventionalcommits.org/):
`type(scope): description`, written in English.
