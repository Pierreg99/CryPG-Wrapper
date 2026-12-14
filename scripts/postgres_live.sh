#!/usr/bin/env bash
# No sudo, no global database, no network listener, no production credentials.
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ "$(id -u)" == 0 ]]; then echo "BLOCKED: PostgreSQL requires unprivileged user"; exit 1; fi
pg=""
if command -v pg_config >/dev/null; then pg="$(pg_config --bindir)"; fi
if [[ ! -x "$pg/initdb" || ! -x "$pg/pg_ctl" ]]; then
  pg="$(find /usr/lib/postgresql -mindepth 2 -maxdepth 2 -type d -name bin 2>/dev/null | sort -V | tail -n 1 || true)"
fi
test -x "$pg/initdb" && test -x "$pg/pg_ctl" || { echo "BLOCKED: installed PostgreSQL server tools unavailable"; exit 1; }
tmp="$(mktemp -d)"
cleanup(){
  if [[ -f "$tmp/data/postmaster.pid" ]]; then "$pg/pg_ctl" -D "$tmp/data" -m fast -w -t 10 stop >/dev/null 2>&1 || true; fi
  if [[ ! -f "$tmp/data/postmaster.pid" ]]; then rm -rf "$tmp"; else echo "BLOCKED: cluster stop not confirmed; temporary cluster retained" >&2; fi
}
trap cleanup EXIT
mkdir -m 700 "$tmp/socket"
"$pg/initdb" -D "$tmp/data" -U crypg_admin --auth-local=trust --auth-host=reject --no-locale --encoding=UTF8 >/dev/null
"$pg/pg_ctl" -D "$tmp/data" -l "$tmp/server.log" -o "-h '' -k $tmp/socket -p 55439 -c max_connections=8 -c shared_buffers=16MB" -w -t 15 start
python3 -m venv "$tmp/venv"
"$tmp/venv/bin/python" -m pip install --disable-pip-version-check --only-binary=:all: 'psycopg[binary]==3.3.9'
"$tmp/venv/bin/python" -m pip check
mkdir -p target
"$tmp/venv/bin/python" -m pip freeze > target/postgres-resolved.txt
"$tmp/venv/bin/python" scripts/integration_sbom.py > target/postgres-sbom.cdx.json
PYTHONPATH=. "$tmp/venv/bin/python" tests/postgres_live.py "$tmp/socket"
