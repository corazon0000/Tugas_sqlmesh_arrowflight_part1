from sqlmesh.core.config import (
    Config,
    ModelDefaultsConfig,
    GatewayConfig,
    DuckDBConnectionConfig,
)

model_defaults = ModelDefaultsConfig(
    dialect="duckdb",
)

duckdb_connection = DuckDBConnectionConfig(
    database="db.db",  
)

gateways = {
    "local_duckdb": GatewayConfig(
        connection=duckdb_connection,
    )
}

config = Config(
    project="belajar_sqlmesh",  
    model_defaults=model_defaults,
    gateways=gateways,
    default_gateway="local_duckdb",
)
