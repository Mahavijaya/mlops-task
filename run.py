import os
import time
import json
import yaml
import logging
import numpy as np
import pandas as pd
logging.basicConfig(
    filename="run.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
start_time = time.time()
with open("config.yaml", "w") as f:
    f.write("""seed: 42
window: 5
version: "v1"
""")
df_raw = pd.read_csv("data.csv", header=None)
df = df_raw[0].str.strip('"').str.split(",", expand=True)
df.columns = df.iloc[0]
df = df[1:].reset_index(drop=True)

print(df.columns.tolist())
try:
    if not os.path.exists("config.yaml"):
        raise FileNotFoundError("config.yaml not found")

    with open("config.yaml", "r") as f:
        config = yaml.safe_load(f)
    required = {"seed", "window", "version"}
    if not isinstance(config, dict) or not required.issubset(config):
        raise ValueError("Invalid config structure")

    seed = int(config["seed"])
    window = int(config["window"])
    version = config["version"]
    np.random.seed(seed)
    logging.info("Config loaded successfully")

    file_path = "data.csv"
    if not os.path.exists(file_path):
        raise FileNotFoundError("data.csv not found")

    if df.empty:
        raise ValueError("Dataset is empty")
    df.columns = df.columns.str.lower().str.strip()
    if "close" not in df.columns:
        raise ValueError("Missing required column: close")
    df["close"] = pd.to_numeric(df["close"], errors="coerce")
    logging.info("Dataset loaded successfully")

    df["rolling_mean"] = df["close"].rolling(window=window).mean()
    
    df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)

    rows_processed = len(df)
    signal_rate = float(df["signal"].mean())

    latency_ms = int((time.time() - start_time) * 1000)

    output = {
        "version": version,
        "rows_processed": rows_processed,
        "metric": "signal_rate",
        "value": round(signal_rate, 4),
        "latency_ms": latency_ms,
        "seed": seed,
        "status": "success"
    }
    with open("metrics.json", "w") as f:
        json.dump(output, f, indent=2)
    print(json.dumps(output, indent=2))
    logging.info("Pipeline completed successfully")

except Exception as e:
    latency_ms = int((time.time() - start_time) * 1000)

    error_output = {
        "status": "error",
        "message": str(e),
        "latency_ms": latency_ms
    }
    print(json.dumps(error_output, indent=2))
    logging.error(str(e))