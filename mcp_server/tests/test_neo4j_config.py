from config.schema import DatabaseConfig, DatabaseProvidersConfig, Neo4jProviderConfig
from services.factories import DatabaseDriverFactory


def test_neo4j_config_preserves_database(monkeypatch):
    monkeypatch.delenv('NEO4J_URI', raising=False)
    monkeypatch.delenv('NEO4J_USER', raising=False)
    monkeypatch.delenv('NEO4J_PASSWORD', raising=False)
    monkeypatch.delenv('NEO4J_DATABASE', raising=False)

    config = DatabaseConfig(
        provider='neo4j',
        providers=DatabaseProvidersConfig(
            neo4j=Neo4jProviderConfig(
                uri='neo4j+s://example.databases.neo4j.io',
                username='user',
                password='secret',
                database='cloud-db',
            )
        ),
    )

    db_config = DatabaseDriverFactory.create_config(config)

    assert db_config['uri'] == 'neo4j+s://example.databases.neo4j.io'
    assert db_config['user'] == 'user'
    assert db_config['password'] == 'secret'
    assert db_config['database'] == 'cloud-db'


def test_neo4j_database_env_overrides_config(monkeypatch):
    monkeypatch.setenv('NEO4J_DATABASE', 'env-db')

    config = DatabaseConfig(
        provider='neo4j',
        providers=DatabaseProvidersConfig(neo4j=Neo4jProviderConfig(database='config-db')),
    )

    db_config = DatabaseDriverFactory.create_config(config)

    assert db_config['database'] == 'env-db'
