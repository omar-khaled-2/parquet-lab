import duckdb
import pandas as pd
from pathlib import Path
import os
for i in range(100000):
    df = pd.DataFrame([
        {"user_id": i % 1000, "project_id": i%10, "dt": "2025-12-27", "metric_a": i*1.1,"job_id": i}
        for i in range(1000)
    ])
    df["user_partition"] = df["user_id"] % 10
    path = Path(f"data/temp/job-{i}.parquet")
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(path)




