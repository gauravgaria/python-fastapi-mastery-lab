# Local PostgreSQL for module P07

Only the `*_postgres.py` tests need a server. Everything else runs without one.

Each test creates its own temporary schema (`lab_test_<random>`) and drops it afterwards. It
does not read or change other schemas. Still, use a database made for the lab, not one that
holds data you care about.

## Option A: Docker (macOS or Ubuntu)

```bash
docker run --name pfm-postgres --detach \
  -e POSTGRES_HOST_AUTH_METHOD=trust -e POSTGRES_DB=pfm_lab \
  -p 127.0.0.1:55432:5432 postgres:17 &&
export LAB_POSTGRES_URL="postgresql+psycopg://postgres@127.0.0.1:55432/pfm_lab"
```

If Docker reports that the port is already allocated, another database is using it. Change
`55432` in both places to a free port, and remove the unstarted container with
`docker rm pfm-postgres`. Never point the URL at a server that holds other data. The server
needs a few seconds to accept connections after it starts.

`trust` disables password checks. The port is bound to `127.0.0.1` only, which makes this
acceptable for a throwaway local database and nothing else.

Stop and remove it with `docker rm --force pfm-postgres`.

## Option B: Homebrew (macOS)

```bash
brew install postgresql@17
brew services start postgresql@17
"$(brew --prefix postgresql@17)/bin/createdb" pfm_lab
export LAB_POSTGRES_URL="postgresql+psycopg://$USER@localhost:5432/pfm_lab"
```

## Option C: apt (Ubuntu)

```bash
sudo apt update && sudo apt install -y postgresql
sudo -u postgres createuser --pwprompt pfm_lab
sudo -u postgres createdb --owner=pfm_lab pfm_lab
export LAB_POSTGRES_URL="postgresql+psycopg://pfm_lab:<your-password>@localhost:5432/pfm_lab"
```

Keep the password in your shell or an untracked `.env` file. Never commit it. The lab does not
load `.env` files itself.

## Run the tests

```bash
uv run pytest tests/labs/p07 -m postgres --target=questions -v   # your answers
uv run pytest tests/labs/p07 -m postgres --target=solutions -v   # reference solutions
```

Without `LAB_POSTGRES_URL` these tests are reported as skipped, with that reason. A skip means
the behaviour was **not verified**.
