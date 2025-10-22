import logging
from .config import load_config
from .idgen import SnowflakeGenerator
from .stores import InMemoryStore, RedisStore, PostgresStore, CassandraStore
from .api import create_app
import redis as redis_lib

cfg = load_config()

machine_id = int(cfg.get('MACHINE_ID', 1))
idgen = SnowflakeGenerator(machine_id)

db_type = cfg.get('DB_TYPE', 'inmemory').lower()
if db_type == 'cassandra':
    backend = CassandraStore(cfg.get('CASSANDRA_HOSTS').split(','), cfg.get('CASSANDRA_KEYSPACE'))
elif db_type == 'postgres':
    backend = PostgresStore(cfg.get('POSTGRES_DSN'))
else:
    backend = InMemoryStore()

r = redis_lib.from_url(cfg.get('REDIS_ADDR'), decode_responses=True)
store = RedisStore(r, backend)

app = create_app(store, idgen, cfg.get('BASE_URL'))

if __name__ == '__main__':
    logging.info('Starting server on port %s', cfg.get('PORT'))
    app.run(host='0.0.0.0', port=int(cfg.get('PORT', 8080)))
