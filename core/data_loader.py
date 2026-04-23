import sqlite3
from pathlib import Path
import pandas as pd

SAMPLE_AADHAAR_DATA = [
    {"state": "Uttar Pradesh", "district": "Lucknow", "demo_updates": 1720, "bio_usage": 1580, "enrolments": 1900},
    {"state": "Uttar Pradesh", "district": "Kanpur", "demo_updates": 1340, "bio_usage": 1210, "enrolments": 1520},
    {"state": "Uttar Pradesh", "district": "Ghaziabad", "demo_updates": 1480, "bio_usage": 1325, "enrolments": 1680},
    {"state": "Uttar Pradesh", "district": "Agra", "demo_updates": 1190, "bio_usage": 1080, "enrolments": 1430},
    {"state": "Uttar Pradesh", "district": "Meerut", "demo_updates": 1275, "bio_usage": 1135, "enrolments": 1550},
    {"state": "Uttar Pradesh", "district": "Varanasi", "demo_updates": 1010, "bio_usage": 940, "enrolments": 1180},
    {"state": "Uttar Pradesh", "district": "Allahabad", "demo_updates": 1115, "bio_usage": 995, "enrolments": 1305},
    {"state": "Uttar Pradesh", "district": "Bareilly", "demo_updates": 980, "bio_usage": 860, "enrolments": 1200},
    {"state": "Uttar Pradesh", "district": "Moradabad", "demo_updates": 920, "bio_usage": 845, "enrolments": 1105},
    {"state": "Uttar Pradesh", "district": "Aligarh", "demo_updates": 1035, "bio_usage": 935, "enrolments": 1240},
    {"state": "Uttar Pradesh", "district": "Saharanpur", "demo_updates": 890, "bio_usage": 780, "enrolments": 1010},
    {"state": "Uttar Pradesh", "district": "Gorakhpur", "demo_updates": 860, "bio_usage": 780, "enrolments": 990},
    {"state": "Uttar Pradesh", "district": "Noida", "demo_updates": 1145, "bio_usage": 1030, "enrolments": 1325},
    {"state": "Uttar Pradesh", "district": "Firozabad", "demo_updates": 980, "bio_usage": 900, "enrolments": 1135},
    {"state": "Uttar Pradesh", "district": "Jhansi", "demo_updates": 1060, "bio_usage": 960, "enrolments": 1270},
    {"state": "Uttar Pradesh", "district": "Muzaffarnagar", "demo_updates": 815, "bio_usage": 760, "enrolments": 930},
    {"state": "Uttar Pradesh", "district": "Mathura", "demo_updates": 780, "bio_usage": 710, "enrolments": 880},
    {"state": "Uttar Pradesh", "district": "Rampur", "demo_updates": 705, "bio_usage": 640, "enrolments": 835},
    {"state": "Uttar Pradesh", "district": "Shahjahanpur", "demo_updates": 740, "bio_usage": 675, "enrolments": 900},
    {"state": "Uttar Pradesh", "district": "Farrukhabad", "demo_updates": 680, "bio_usage": 620, "enrolments": 770},
]


def ensure_database(db_path: Path) -> None:
    if db_path.exists():
        return

    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.executescript(
            '''
            CREATE TABLE IF NOT EXISTS demographic (
                state TEXT NOT NULL,
                district TEXT NOT NULL,
                demo_updates INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS biometric (
                state TEXT NOT NULL,
                district TEXT NOT NULL,
                bio_usage INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS enrolment (
                state TEXT NOT NULL,
                district TEXT NOT NULL,
                enrolments INTEGER NOT NULL
            );
            '''
        )

        demographic_rows = [
            (row["state"], row["district"], row["demo_updates"])
            for row in SAMPLE_AADHAAR_DATA
        ]
        biometric_rows = [
            (row["state"], row["district"], row["bio_usage"])
            for row in SAMPLE_AADHAAR_DATA
        ]
        enrolment_rows = [
            (row["state"], row["district"], row["enrolments"])
            for row in SAMPLE_AADHAAR_DATA
        ]

        cursor.executemany(
            "INSERT INTO demographic (state, district, demo_updates) VALUES (?, ?, ?)",
            demographic_rows,
        )
        cursor.executemany(
            "INSERT INTO biometric (state, district, bio_usage) VALUES (?, ?, ?)",
            biometric_rows,
        )
        cursor.executemany(
            "INSERT INTO enrolment (state, district, enrolments) VALUES (?, ?, ?)",
            enrolment_rows,
        )
        conn.commit()


def get_aadhaar_data(db_path: Path):
    with sqlite3.connect(db_path) as conn:
        demo_df = pd.read_sql_query("SELECT state, district, demo_updates FROM demographic", conn)
        bio_df = pd.read_sql_query("SELECT state, district, bio_usage FROM biometric", conn)
        enr_df = pd.read_sql_query("SELECT state, district, enrolments FROM enrolment", conn)
    return demo_df, bio_df, enr_df
