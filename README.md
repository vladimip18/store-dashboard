# Store Dashboard Setup

A minimal Python command-line project showing how to keep local configuration outside source code. It uses only Python's standard library and prints whether an API key is configured without displaying its value.

## Get the project

```bash
git clone https://github.com/vladimip18/store-dashboard.git
cd store-dashboard
```

## Setup

Create and activate a virtual environment:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

There are no third-party packages to install. `requirements.txt` documents that the project has no external dependencies.

Copy the example configuration and edit the local file:

```powershell
Copy-Item .env.example .env
```

On macOS or Linux use `cp .env.example .env`. Set `APP_NAME` to the name you want to show and set `API_KEY` to a local development value if you have one. Do not share or commit `.env`; Git ignores it. `.env.example` lists the required keys and contains only a placeholder.

## Run

```bash
python main.py
```

Expected output:

```text
Application: Store Dashboard Setup
API_KEY loaded: True
```

If a required value is missing, the program prints which setting needs to be added and exits with an error status. It never prints the API key itself.

## Dependencies

The program uses only modules included with Python: `os`, `sys`, and `pathlib`. No internet connection or third-party package installation is needed.

## SQL exercises

The file `exercises.sql` contains the eight read-only queries for the course exercises. Run each query separately in DBeaver, or run the complete file with `psql`:

```bash
psql -U postgres -d postgres -f exercises.sql
```

If PostgreSQL is in the course container named `pg`, start it first with `docker start pg`. In Windows PowerShell, you can pass the file into the container like this:

```powershell
Get-Content -Raw .\exercises.sql | docker exec -i pg psql -U postgres -d postgres
```

The ninth exercise is answered in comments at the end of `exercises.sql` because it asks for an explanation rather than SQL.
