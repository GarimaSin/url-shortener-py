import os
def load_config():
    return {
        'BASE_URL': os.getenv('BASE_URL', 'http://localhost:8080'),
        'DB_TYPE': os.getenv('DB_TYPE', 'inmemory'),
        'REDIS_ADDR': os.getenv('REDIS_ADDR', 'redis://localhost:6379'),
        'POSTGRES_DSN': os.getenv('POSTGRES_DSN', 'postgres://shortuser:shortpass@localhost:5432/shortdb'),
        'CASSANDRA_HOSTS': os.getenv('CASSANDRA_HOSTS', '127.0.0.1'),
        'CASSANDRA_KEYSPACE': os.getenv('CASSANDRA_KEYSPACE', 'urlshort'),
        'MACHINE_ID': os.getenv('MACHINE_ID', '1'),
        'PORT': os.getenv('PORT', '8080')
    }
