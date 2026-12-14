"""Local bounded vector storage and caller-owned PostgreSQL connection adapter."""
import json
import math
import sqlite3

def key(value):
    if not isinstance(value,str) or not 1<=len(value)<=128 or "\x00" in value:raise ValueError("invalid key")
    return value

def vector(value,dimension):
    if not isinstance(value,(list,tuple)) or len(value)!=dimension:raise ValueError("dimension")
    if any(type(x) not in (int,float) or not -1e12<=x<=1e12 for x in value):raise ValueError("finite bounded number required")
    norm=math.hypot(*value)
    if not norm:raise ValueError("zero vector")
    return [x/norm for x in value]

class VectorStore:
    """SQLite persistence; exact cosine search, no embedding provider or network."""
    def __init__(self,path,dimension):
        if type(dimension) is not int or not 1<=dimension<=128:raise ValueError("dimension")
        self.dimension=dimension
        self.db=sqlite3.connect(path,timeout=2,isolation_level=None)
        try:
            self.db.execute("BEGIN IMMEDIATE")
            self.db.execute("CREATE TABLE IF NOT EXISTS vector_meta (id INTEGER PRIMARY KEY CHECK(id=1), dimension INTEGER NOT NULL)")
            self.db.execute("INSERT OR IGNORE INTO vector_meta VALUES (1,?)",(dimension,))
            if self.db.execute("SELECT dimension FROM vector_meta WHERE id=1").fetchone()!=(dimension,):raise ValueError("store dimension mismatch")
            self.db.execute("CREATE TABLE IF NOT EXISTS vectors (id TEXT PRIMARY KEY, vec TEXT NOT NULL)")
            self.db.commit()
        except BaseException:
            self.db.close();raise
    def close(self):self.db.close()
    def __enter__(self):return self
    def __exit__(self,*args):self.close()
    def put(self,ident,value):
        ident=key(ident);payload=json.dumps(vector(value,self.dimension),allow_nan=False)
        self.db.execute("BEGIN IMMEDIATE")
        try:
            if self.db.execute("SELECT COUNT(*) FROM vectors").fetchone()[0]>=1024 and not self.db.execute("SELECT 1 FROM vectors WHERE id=?",(ident,)).fetchone():raise ValueError("store limit")
            self.db.execute("INSERT INTO vectors VALUES (?,?) ON CONFLICT(id) DO UPDATE SET vec=excluded.vec",(ident,payload))
            self.db.commit()
        except BaseException:self.db.rollback();raise
    def delete(self,ident):
        return self.db.execute("DELETE FROM vectors WHERE id=?",(key(ident),)).rowcount==1
    def search(self,value,limit=5):
        if type(limit) is not int or not 1<=limit<=20:raise ValueError("limit")
        query=vector(value,self.dimension)
        rows=self.db.execute("SELECT id,vec FROM vectors ORDER BY id LIMIT 1025").fetchall()
        if len(rows)>1024:raise ValueError("store limit")
        scores=[(ident,math.fsum(a*b for a,b in zip(query,vector(json.loads(raw),self.dimension)))) for ident,raw in rows]
        return sorted(scores,key=lambda item:(-item[1],item[0]))[:limit]

def postgres_lookup(connection,name):
    """No connection creation or credentials. Caller supplies trusted psycopg connection
    with configured timeout, least privilege and a registry table.
    Caller owns transaction, TLS and connection lifecycle."""
    with connection.cursor() as cursor:
        cursor.execute("SELECT version FROM registry WHERE name = %s",(key(name),))
        row=cursor.fetchone()
    return None if row is None else row[0]
