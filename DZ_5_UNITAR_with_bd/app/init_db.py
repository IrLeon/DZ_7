


from pathlib import Path
import sqlite3
import sys
import pandas as pd

_root = str(Path(__file__).resolve().parent.parent)
if _root not in sys.path:
    sys.path.insert(0, _root)

from app.config import ACTIVITIES_FILE, Base_Dir

conn = sqlite3.connect(Base_Dir / "data" / "activities.db")
try:
    df = pd.read_csv(ACTIVITIES_FILE)
    df.to_sql("activities", conn, if_exists="replace", index=False)
finally:
    conn.close()