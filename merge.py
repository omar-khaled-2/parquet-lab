import duckdb
import pandas as pd
from pathlib import Path
import os




con = duckdb.connect()




con.execute("""
COPY (
    SELECT *
    FROM read_parquet('data/temp/*.parquet')
)
TO 'data/projects/'
(FORMAT PARQUET, PARTITION_BY (dt,user_partition), OVERWRITE TRUE);
""")


con.close()

