import os
import sqlite3
from typing import Any, Dict, List

import pandas as pd

# =========================
# 1. Konfigurasi Database
# =========================
DB_PATH = "bali_tourism.db"

# Daftar tabel yang dianggap aman untuk diakses
SAFE_TABLES = [
    "attractions",
    "hotels",
    "restaurants",
    "cultural_events",
    "transportation",
    "reviews",
    "logs",
]


# =========================
# 2. Helper Functions
# =========================
def get_connection():
    """
    Membuat koneksi SQLite dengan foreign key aktif
    dan mengembalikan hasil sebagai dictionary.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.row_factory = sqlite3.Row
    return conn


def is_safe_table(table_name: str) -> bool:
    """Cek apakah nama tabel termasuk daftar tabel yang aman."""
    return table_name in SAFE_TABLES


# =========================
# 3. Init Database
# =========================
def init_database() -> str:
    """
    Membuat database Bali Tourism lengkap dengan struktur tabel.
    Jika database sudah ada, pastikan struktur tetap sesuai.
    """
    conn = get_connection()
    cursor = conn.cursor()

    # --- Tabel Attractions ---
    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS attractions (
        attraction_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        description TEXT,
        location TEXT NOT NULL,
        opening_hours TEXT,
        ticket_price REAL
    )
    """
    )
    cursor.execute(
        "CREATE INDEX IF NOT EXISTS idx_attractions_category ON attractions(category);"
    )

    # --- Tabel Hotels ---
    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS hotels (
        hotel_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        location TEXT NOT NULL,
        star_rating INTEGER CHECK(star_rating BETWEEN 1 AND 5),
        price_per_night REAL,
        description TEXT
    )
    """
    )
    cursor.execute(
        "CREATE INDEX IF NOT EXISTS idx_hotels_location ON hotels(location);"
    )

    # --- Tabel Restaurants ---
    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS restaurants (
        restaurant_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        location TEXT NOT NULL,
        cuisine TEXT,
        price_range TEXT,
        description TEXT
    )
    """
    )
    cursor.execute(
        "CREATE INDEX IF NOT EXISTS idx_restaurants_location ON restaurants(location);"
    )

    # --- Tabel Cultural Events ---
    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS cultural_events (
        event_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        location TEXT NOT NULL,
        date TEXT,
        description TEXT,
        ticket_price REAL
    )
    """
    )
    cursor.execute(
        "CREATE INDEX IF NOT EXISTS idx_events_date ON cultural_events(date);"
    )

    # --- Tabel Transportation ---
    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS transportation (
        transport_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        type TEXT NOT NULL CHECK(type IN ('Taxi', 'Shuttle', 'Rental')),
        price_range TEXT,
        description TEXT
    )
    """
    )

    # --- Tabel Reviews ---
    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS reviews (
        review_id INTEGER PRIMARY KEY AUTOINCREMENT,
        entity_type TEXT NOT NULL CHECK(entity_type IN ('attraction', 'hotel', 'restaurant')),
        entity_id INTEGER NOT NULL,
        user_name TEXT NOT NULL,
        rating INTEGER NOT NULL CHECK(rating BETWEEN 1 AND 5),
        comment TEXT,
        FOREIGN KEY(entity_id) REFERENCES attractions(attraction_id) ON DELETE CASCADE
    )
    """
    )
    cursor.execute(
        "CREATE INDEX IF NOT EXISTS idx_reviews_entity_type_id ON reviews(entity_type, entity_id);"
    )

    # --- Tabel Logs ---
    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        query TEXT,
        result_count INTEGER,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """
    )

    conn.commit()
    conn.close()

    # Isi dengan sample data jika kosong
    seed_database()
    return "Bali Tourism database initialized successfully with sample data."


# =========================
# 4. Seed Data
# =========================
def seed_database():
    """
    Mengisi database dengan sample data awal hanya jika tabel kosong.
    Data berasal dari file seed_data.py
    """
    try:
        from seed_data import (
            get_seed_attractions,
            get_seed_cultural_events,
            get_seed_hotels,
            get_seed_restaurants,
            get_seed_reviews,
            get_seed_transportation,
        )
    except ImportError:
        print("⚠️ Tidak dapat memuat seed_data.py. Pastikan file tersedia.")
        return

    conn = get_connection()
    cursor = conn.cursor()

    # --- Insert jika tabel kosong ---
    if cursor.execute("SELECT COUNT(*) FROM attractions").fetchone()[0] == 0:
        cursor.executemany(
            """
        INSERT INTO attractions (name, category, description, location, opening_hours, ticket_price)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
            get_seed_attractions(),
        )

    if cursor.execute("SELECT COUNT(*) FROM hotels").fetchone()[0] == 0:
        cursor.executemany(
            """
        INSERT INTO hotels (name, location, star_rating, price_per_night, description)
        VALUES (?, ?, ?, ?, ?)
        """,
            get_seed_hotels(),
        )

    if cursor.execute("SELECT COUNT(*) FROM restaurants").fetchone()[0] == 0:
        cursor.executemany(
            """
        INSERT INTO restaurants (name, location, cuisine, price_range, description)
        VALUES (?, ?, ?, ?, ?)
        """,
            get_seed_restaurants(),
        )

    if cursor.execute("SELECT COUNT(*) FROM cultural_events").fetchone()[0] == 0:
        cursor.executemany(
            """
        INSERT INTO cultural_events (name, location, date, description, ticket_price)
        VALUES (?, ?, ?, ?, ?)
        """,
            get_seed_cultural_events(),
        )

    if cursor.execute("SELECT COUNT(*) FROM transportation").fetchone()[0] == 0:
        cursor.executemany(
            """
        INSERT INTO transportation (name, type, price_range, description)
        VALUES (?, ?, ?, ?)
        """,
            get_seed_transportation(),
        )

    if cursor.execute("SELECT COUNT(*) FROM reviews").fetchone()[0] == 0:
        cursor.executemany(
            """
        INSERT INTO reviews (entity_type, entity_id, user_name, rating, comment)
        VALUES (?, ?, ?, ?, ?)
        """,
            get_seed_reviews(),
        )

    conn.commit()
    conn.close()


# =========================
# 5. Logging Query
# =========================
def log_query(query: str, result_count: int):
    """Mencatat query yang dijalankan untuk keperluan analitik."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO logs (query, result_count) VALUES (?, ?)", (query, result_count)
    )
    conn.commit()
    conn.close()


# =========================
# 6. Execute Query
# =========================
def execute_sql_query(query: str) -> List[Dict[str, Any]]:
    """
    Jalankan query SELECT dengan validasi keamanan.
    Hanya SELECT yang diizinkan, mencegah SQL injection.
    """
    query = query.strip()

    if not query.upper().startswith("SELECT"):
        return [{"error": "Only SELECT queries are allowed for safety reasons."}]

    forbidden = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER"]
    if any(keyword in query.upper() for keyword in forbidden):
        return [{"error": "Query contains forbidden keyword."}]

    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()
        log_query(query, len(rows))
        conn.close()

        return [{k: row[k] for k in row.keys()} for row in rows]

    except sqlite3.Error as e:
        return [{"error": str(e)}]


# =========================
# 7. Get Schema & Sample Data
# =========================
def get_table_schema() -> Dict[str, Any]:
    """
    Mengambil struktur tabel (schema) dari database.
    """
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [t[0] for t in cursor.fetchall() if t[0] in SAFE_TABLES]

        schema = {}
        for table_name in tables:
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            schema[table_name] = [
                {
                    "name": col[1],
                    "type": col[2],
                    "notnull": bool(col[3]),
                    "pk": bool(col[5]),
                }
                for col in columns
            ]

        conn.close()
        return schema
    except sqlite3.Error as e:
        return {"error": str(e)}


def get_database_info() -> Dict[str, Any]:
    """
    Menggabungkan schema dan sample data dari masing-masing tabel.
    """
    if not os.path.exists(DB_PATH):
        init_database()

    schema = get_table_schema()
    sample_data = {}

    for table_name in SAFE_TABLES:
        sample_data[table_name] = execute_sql_query(
            f"SELECT * FROM {table_name} LIMIT 3"
        )

    return {"schema": schema, "sample_data": sample_data}


# =========================
# 8. Export Table to CSV
# =========================
def export_table_to_csv(table_name: str, output_dir: str = "exports") -> str:
    """
    Export data dari tabel ke file CSV.
    Berguna untuk backup atau analisis data.
    """
    if not is_safe_table(table_name):
        return f"Tabel {table_name} tidak diizinkan untuk diekspor."

    if not os.path.exists(DB_PATH):
        init_database()

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    conn = get_connection()
    try:
        df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
        csv_path = os.path.join(output_dir, f"{table_name}.csv")
        df.to_csv(csv_path, index=False, encoding="utf-8")
        return f"✅ Data dari tabel '{table_name}' berhasil diekspor ke {csv_path}"
    except sqlite3.Error as e:
        return f"Error export data: {e}"
    finally:
        conn.close()


# =========================
# 9. Wrapper untuk Agent
# =========================
def text_to_sql(sql_query: str) -> Dict[str, Any]:
    """
    Fungsi wrapper agar agent hanya bisa menjalankan query SELECT.
    """
    if not os.path.exists(DB_PATH):
        init_database()

    results = execute_sql_query(sql_query)
    return {"query": sql_query, "results": results}


# =========================
# 10. Preview Data
# =========================
def preview_data(table_name: str, limit: int = 5):
    """
    Menampilkan sample data dari tabel tertentu untuk debugging.
    """
    if not is_safe_table(table_name):
        print(f"Tabel '{table_name}' tidak diizinkan.")
        return

    if not os.path.exists(DB_PATH):
        init_database()

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(f"SELECT * FROM {table_name} LIMIT {limit}")
        rows = cursor.fetchall()
        if len(rows) == 0:
            print(f"Tabel '{table_name}' kosong.")
        else:
            col_names = [description[0] for description in cursor.description]
            print("\t".join(col_names))
            print("-" * 60)
            for row in rows:
                print("\t".join(str(x) for x in row))
    except sqlite3.Error as e:
        print(f"Error membaca tabel {table_name}: {e}")
    finally:
        conn.close()


# =========================
# 11. Interactive Mode
# =========================
def interactive_terminal():
    """
    Mode interaktif untuk melihat isi database dari terminal.
    """
    print("\n=== Bali Tourism Database Interactive Mode ===")
    print("Ketik 'exit' untuk keluar")
    print(f"Pilihan tabel: {', '.join(SAFE_TABLES)}")

    while True:
        table_name = input("\nMasukkan nama tabel: ").strip()
        if table_name.lower() == "exit":
            print("Keluar dari interactive mode.")
            break
        elif is_safe_table(table_name):
            preview_data(table_name, limit=10)
        else:
            print("Nama tabel tidak valid.")


# =========================
# 12. Run Directly
# =========================
if __name__ == "__main__":
    print(init_database())
    print("Database ready!")
    preview_data("attractions")
    preview_data("hotels")
    print(export_table_to_csv("attractions"))
