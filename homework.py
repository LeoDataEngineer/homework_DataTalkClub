

import pandas as pd
import argparse
from sqlalchemy import create_engine

# -------------------------
# Parse arguments
# -------------------------
parser = argparse.ArgumentParser()
parser.add_argument("--user", required=True)
parser.add_argument("--password", required=True)
parser.add_argument("--host", required=True)
parser.add_argument("--port", required=True)
parser.add_argument("--db", required=True)
args = parser.parse_args()

# -------------------------
# Postgres connection
# -------------------------
engine = create_engine(
    f"postgresql://{args.user}:{args.password}@{args.host}:{args.port}/{args.db}"
)

# -------------------------
# Load trip data (Parquet)
# -------------------------
url_trip = "https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2025-11.parquet"

df_trip = pd.read_parquet(url_trip)

df_trip.to_sql(
    name="green_taxi_trips",
    con=engine,
    if_exists="replace",
    index=False
)

print(f"Inserted {len(df_trip)} rows into green_taxi_trips")

# -------------------------
# Load zones
# -------------------------
url_zones = "https://github.com/DataTalksClub/nyc-tlc-data/releases/download/misc/taxi_zone_lookup.csv"

df_zones = pd.read_csv(url_zones)

df_zones.to_sql(
    name="zones",
    con=engine,
    if_exists="replace",
    index=False
)

print(f"Inserted {len(df_zones)} rows into zones")
print("Ingestion completed")
