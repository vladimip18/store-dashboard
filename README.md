# Store Dashboard Setup

A minimal Python command-line project that demonstrates virtual environments and safe configuration with `python-dotenv`. It prints the application name and whether an API key is configured, without ever displaying the key.

## Setup

```powershell
git clone <repository-url>
cd store-dashboard
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

On macOS or Linux, create and activate the environment with:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Open `.env` and set `APP_NAME` to the name you want to show. Set `API_KEY` to a local development value if you have one. Do not share or commit `.env`; it is ignored by Git. `.env.example` documents the required keys and contains no real credentials.

## Run

```bash
python main.py
```

Expected output:

```text
Application: Store Dashboard Setup
API_KEY loaded: True
```

If a required value is missing, the program prints which setting needs to be added and exits with an error status. The API key itself is never printed.

## Dependencies

- `python-dotenv` loads values from `.env` into the process environment.
- `requests` is included as the example project dependency for future HTTP requests.

Install all dependencies with `python -m pip install -r requirements.txt`.
