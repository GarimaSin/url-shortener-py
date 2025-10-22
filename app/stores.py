import time
from dataclasses import dataclass
import redis as redis_lib

@dataclass
class Record:
    short_code: str
    long_url: str
    created_at: float = time.time()

class Store:
    def put(self, short: str, long: str): raise NotImplementedError
    def get(self, short: str) -> str: raise NotImplementedError

class InMemoryStore(Store):
    def __init__(self):
        self.m = {}
    def put(self, short: str, long: str):
        self.m[short] = Record(short, long, time.time())
    def get(self, short: str):
        r = self.m.get(short)
        if not r: raise KeyError('not found')
        return r.long_url

class RedisStore(Store):
    def __init__(self, client: redis_lib.Redis, backend: Store, ttl=86400):
        self.cli = client; self.backend = backend; self.ttl = ttl
    def put(self, short: str, long: str):
        self.backend.put(short, long)
        try: self.cli.set(short, long, ex=self.ttl)
        except: pass
    def get(self, short: str):
        try:
            v = self.cli.get(short)
            if v: return v
        except: pass
        try:
            v = self.backend.get(short)
            try: self.cli.set(short, v, ex=self.ttl)
            except: pass
            return v
        except: pass
        raise KeyError('not found')

class PostgresStore(Store):
    def __init__(self, dsn: str):
        import psycopg2
        self.conn = psycopg2.connect(dsn)
        self._ensure_table()
    def _ensure_table(self):
        cur = self.conn.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS urls (short_code TEXT PRIMARY KEY, long_url TEXT NOT NULL, created_at TIMESTAMP DEFAULT NOW())")
        self.conn.commit(); cur.close()
    def put(self, short: str, long: str):
        cur = self.conn.cursor()
        cur.execute("INSERT INTO urls (short_code, long_url) VALUES (%s,%s) ON CONFLICT (short_code) DO NOTHING", (short, long))
        self.conn.commit(); cur.close()
    def get(self, short: str):
        cur = self.conn.cursor(); cur.execute("SELECT long_url FROM urls WHERE short_code=%s LIMIT 1", (short,))
        row = cur.fetchone(); cur.close()
        if not row: raise KeyError('not found')
        return row[0]

class CassandraStore(Store):
    def __init__(self, hosts, keyspace='urlshort'):
        from cassandra.cluster import Cluster
        self.cluster = Cluster(hosts); self.session = self.cluster.connect()
        self.session.execute(f"CREATE KEYSPACE IF NOT EXISTS {keyspace} WITH replication = {{'class':'SimpleStrategy','replication_factor':1}};")
        self.session.set_keyspace(keyspace)
        self.session.execute("CREATE TABLE IF NOT EXISTS urls (short_code text PRIMARY KEY, long_url text, created_at timestamp)")
    def put(self, short: str, long: str):
        self.session.execute("INSERT INTO urls (short_code, long_url, created_at) VALUES (%s, %s, toTimestamp(now()))", (short, long))
    def get(self, short: str):
        row = self.session.execute("SELECT long_url FROM urls WHERE short_code=%s LIMIT 1", (short,)).one()
        if not row: raise KeyError('not found')
        return row.long_url
