"""Disposable PostgreSQL integration; private local socket only."""
import os
import pathlib
import sys
import psycopg
from adapters.database import postgres_lookup
sock=pathlib.Path(sys.argv[1]).resolve(strict=True)
assert sock.is_dir() and sock.stat().st_mode & 0o077==0
params=dict(host=str(sock),port=55439,dbname="postgres",connect_timeout=3)
with psycopg.connect(**params,user="crypg_admin") as conn:
    with conn.cursor() as c:
        c.execute("CREATE ROLE crypg_reader LOGIN")
        c.execute("CREATE TABLE registry (name TEXT PRIMARY KEY, version INTEGER NOT NULL)")
        c.execute("INSERT INTO registry VALUES (%s,%s)",("local_add",1))
        c.execute("GRANT SELECT ON registry TO crypg_reader")
        c.execute("SELECT current_setting('listen_addresses'), version()")
        addresses,version=c.fetchone()
        assert addresses==""
        print(version)
with psycopg.connect(**params,user="crypg_reader",options="-c statement_timeout=2000") as conn:
    assert postgres_lookup(conn,"local_add")==1
    assert postgres_lookup(conn,"missing") is None
    assert postgres_lookup(conn,"x' OR 1=1 --") is None
    try:
        conn.execute("DELETE FROM registry")
    except psycopg.errors.InsufficientPrivilege:
        conn.rollback()
    else:raise AssertionError("read-only role can write")
    assert postgres_lookup(conn,"local_add")==1
print("PostgreSQL live private-socket lookup and permission smoke passed")
