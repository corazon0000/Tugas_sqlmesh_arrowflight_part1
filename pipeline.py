import os
import duckdb
import pandas as pd
import xml.etree.ElementTree as ET
from sqlmesh.core.context import Context


if __name__ == "__main__":
    print("STEP 1: bikin tabel raw.raw_payments dari payments_large.xml ...")

    tree = ET.parse("raw/payments_large.xml")
    root = tree.getroot()

    rows = []

    for p in root.iter("payment"):
        rows.append(
            {
                "payment_id": p.findtext("payment_id"),
                "customer_id": p.findtext("customer_id"),
                "payment_method": p.findtext("payment_method"),
                "payment_date": p.findtext("payment_date"),
                "amount": p.findtext("amount"),
            }
        )

    df = pd.DataFrame(rows)

    con = duckdb.connect("db.db")
    con.execute("CREATE SCHEMA IF NOT EXISTS raw;")
    con.register("payments_df", df)
    con.execute(
        "CREATE OR REPLACE TABLE raw.raw_payments AS SELECT * FROM payments_df;"
    )
    con.close()

    print("STEP 1: DONE\n")

    print("STEP 2: jalanin SQLMesh plan + apply ...")

    context = Context(paths=".")

    plan = context.plan("prod")

    context.apply(plan)

    print("STEP 2: DONE\n")

    print("STEP 3: export marts.fct_customer_revenue ke DuckLake ...")

    os.makedirs("ducklake/data_files", exist_ok=True)

    con = duckdb.connect("db.db")
    con.execute("INSTALL ducklake;")
    con.execute("LOAD ducklake;")

    con.execute(
        """
        ATTACH 'ducklake:ducklake/metadata.ducklake' AS ducklake_db
        (DATA_PATH 'ducklake/data_files');
        """
    )

    con.execute(
        """
        CREATE OR REPLACE TABLE ducklake_db.fct_customer_revenue AS
        SELECT * FROM marts.fct_customer_revenue;
        """
    )

    con.close()
    print("STEP 3: DONE\n")

    print("SELESAI: RAW XML -> DuckDB -> SQLMesh -> DuckLake")