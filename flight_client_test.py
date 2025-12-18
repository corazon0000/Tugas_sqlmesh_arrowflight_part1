import pyarrow.flight as flight

client = flight.FlightClient("grpc://localhost:8815")

sql = "SELECT * FROM lake.fct_customer_revenue;"

# Ticket isinya SQL
ticket = flight.Ticket(sql.encode("utf-8"))

reader = client.do_get(ticket)
table = reader.read_all()

print(table.to_pandas())
