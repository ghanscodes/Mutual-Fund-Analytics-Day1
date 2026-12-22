import sqlite3

conn = sqlite3.connect("bluestock_mf.db")
cursor = conn.cursor()

with open("sql/analysis_queries.sql", "r") as file:
    content = file.read()

lines = [
    line for line in content.splitlines()
    if not line.strip().startswith("--")
]

queries = [q.strip() for q in "\n".join(lines).split(";") if q.strip()]

print("Total queries:", len(queries))

for i, query in enumerate(queries, 1):
    try:
        result = cursor.execute(query).fetchall()
        print(f"Query {i}: PASSED - {len(result)} rows")
    except Exception as error:
        print(f"Query {i}: FAILED - {error}")

conn.close()