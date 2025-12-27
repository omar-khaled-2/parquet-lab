import duckdb
import time
import json

conn = duckdb.connect()

total_time = 0
iter_num = 100
for i in range(iter_num):
    start_time = time.time()
    rows = conn.execute("""
    SELECT * FROM read_parquet('data/projects/') 
    WHERE dt = '2025-12-27' AND user_id = 50;    
""").fetchdf()

    end_time = time.time()

    total_time += end_time - start_time


rows.to_json("data/projects.json", orient="records", date_format="iso")

print(f"Query execution time: {total_time / iter_num:.10f} seconds")