import duckdb
import pyarrow as pa
import pyarrow.flight as flight


DUCKDB_PATH = "db.db"

ATTACH_SQL = """
INSTALL ducklake;
LOAD ducklake;
ATTACH 'ducklake:ducklake/metadata.ducklake' AS lake
(DATA_PATH 'ducklake/data_files');
"""


def run_query_as_arrow(sql: str) -> pa.Table:
    # Biar aman buat server, kita bikin koneksi per request
    con = duckdb.connect(DUCKDB_PATH, read_only=True)
    con.execute(ATTACH_SQL)
    table = con.execute(sql).fetch_arrow_table()
    con.close()
    return table


class DuckDBFlightServer(flight.FlightServerBase):
    # Client akan kirim Ticket berisi SQL (bytes).
    def do_get(self, context, ticket):
        sql = ticket.ticket.decode("utf-8")
        table = run_query_as_arrow(sql)

        reader = pa.RecordBatchReader.from_batches(
            table.schema, table.to_batches()
        )
        return flight.RecordBatchStream(reader)


if __name__ == "__main__":
    server = DuckDBFlightServer(("0.0.0.0", 8815))
    print("Airport (Flight) server running on grpc://localhost:8815")
    server.serve()
