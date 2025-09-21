import streamlit as st
import pandas as pd
import sqlite3
import os

from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.tools import tool

# Import database tools
from database_ananta import text_to_sql, init_database, get_database_info, DB_PATH

# =========================
# 1. Page Configuration and Title
# =========================
st.set_page_config(
    page_title="Bali Tourism AI Guide",
    page_icon="🌴",
    layout="wide"
)

st.title("🌴 Bali Tourism AI Guide")
st.caption("Temukan rekomendasi tempat wisata, hotel, restoran, dan event budaya di Bali.")

# =========================
# 2. Sidebar - Settings
# =========================
with st.sidebar:
    st.subheader("⚙️ Settings")

    google_api_key = st.text_input(
        "Google AI API Key",
        type="password",
        help="Masukkan Google Gemini API Key Anda"
    )

    reset_button = st.button("🔄 Reset Percakapan", help="Bersihkan riwayat percakapan dan mulai baru")
    init_db_button = st.button("🗄️ Initialize Database", help="Buat database dan isi dengan data sample")

    if init_db_button:
        with st.spinner("Mempersiapkan database pariwisata Bali..."):
            result = init_database()
            st.success(result)

# =========================
# 3. Upload File CSV
# =========================
st.subheader("📂 Upload Data Tambahan")

uploaded_file = st.file_uploader("Upload file CSV untuk menambahkan data baru", type=["csv"])

table_options = {
    "Tempat Wisata": "attractions",
    "Hotel": "hotels",
    "Restoran": "restaurants",
    "Event Budaya": "cultural_events",
    "Ulasan": "reviews"
}

selected_table = st.selectbox("Pilih tabel tujuan:", list(table_options.keys()))

# --- Schema Database yang benar ---
EXPECTED_SCHEMA = {
    "attractions": ["name", "category", "description", "location", "opening_hours", "ticket_price"],
    "hotels": ["name", "location", "star_rating", "price_per_night", "description"],
    "restaurants": ["name", "location", "cuisine", "price_range", "description"],
    "cultural_events": ["name", "location", "date", "description", "ticket_price"],
    "reviews": ["entity_type", "entity_id", "user_name", "rating", "comment"]
}

def validate_csv(df, expected_columns):
    """
    Validasi apakah CSV memiliki kolom yang sesuai dengan tabel tujuan.
    Memberikan feedback yang jelas jika ada kolom yang hilang.
    """
    missing = [col for col in expected_columns if col not in df.columns]
    if missing:
        st.error(f"""
        **CSV Validation Error**  
        ❌ Kolom yang hilang: {', '.join(missing)}  
        Kolom ditemukan di CSV: {', '.join(df.columns)}  
        Kolom yang diharapkan: {', '.join(expected_columns)}
        """)
        raise ValueError(f"Kolom berikut tidak ada di CSV: {', '.join(missing)}")

def append_csv_to_db(file, table_name):
    """
    Menambahkan data dari CSV ke tabel yang dipilih.
    - Validasi schema kolom
    - Preview data
    - Simpan ke database SQLite
    """
    if not os.path.exists(DB_PATH):
        init_database()

    try:
        df = pd.read_csv(file)

        # Validasi kolom CSV
        validate_csv(df, EXPECTED_SCHEMA[table_name])

        st.write("Preview CSV yang diupload:")
        st.dataframe(df.head())

        # Simpan data ke database
        conn = sqlite3.connect(DB_PATH)
        df.to_sql(table_name, conn, if_exists='append', index=False)
        conn.close()
        st.success(f"✅ Data berhasil ditambahkan ke tabel **{table_name}**")

    except Exception as e:
        st.error(f"Gagal upload CSV: {e}")

if uploaded_file and selected_table:
    if st.button("🚀 Import CSV ke Database"):
        append_csv_to_db(uploaded_file, table_options[selected_table])

st.markdown("---")

# =========================
# 4. API Key Validation
# =========================
if not google_api_key:
    st.info("Masukkan Google AI API key Anda di sidebar untuk memulai.", icon="🗝️")
    st.stop()

# =========================
# 5. LangChain Tools
# =========================
@tool
def execute_sql(sql_query: str):
    """
    Jalankan query SQL terhadap database pariwisata Bali dengan aman.
    Hanya izinkan SELECT query untuk mencegah SQL injection.
    """
    forbidden_keywords = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER"]
    if any(keyword in sql_query.upper() for keyword in forbidden_keywords):
        return "⚠️ Query ini tidak diizinkan demi keamanan database."

    result = text_to_sql(sql_query)
    rows = result.get("results", [])

    if not rows:
        return f"Tidak ada hasil untuk query berikut:\n```sql\n{sql_query}\n```"

    # Buat tabel markdown dari hasil query
    headers = list(rows[0].keys())
    table_md = "| " + " | ".join(headers) + " |\n"
    table_md += "| " + " | ".join(["---"] * len(headers)) + " |\n"

    for row in rows:
        table_md += "| " + " | ".join(str(row[h]) for h in headers) + " |\n"

    return f"```sql\n{sql_query}\n```\n\n**Hasil Query:**\n{table_md}"

@tool
def get_schema_info():
    """Mengambil struktur database dan sample data untuk membantu LLM memahami database."""
    return get_database_info()

# =========================
# 6. Prompt untuk LLM
# =========================
tourism_prompt = """
Kamu adalah asisten AI yang ahli dalam pariwisata Bali.
Gunakan database untuk membantu wisatawan menemukan informasi.

Instruksi:
1. Jawab hanya pertanyaan terkait pariwisata Bali.
2. Jika pertanyaan tidak relevan, tolak dengan sopan.
3. Gunakan `get_schema_info` untuk memahami struktur database.
4. Jika butuh data, buat query SELECT yang valid dan jalankan dengan `execute_sql`.
5. Jawaban harus natural, jelas, dan tidak hanya data mentah.

Output:
- Berikan penjelasan singkat.
- Sertakan tabel hasil query jika relevan.
- Jangan tampilkan query SQL kecuali untuk debugging.
"""

# =========================
# 7. Agent Initialization
# =========================
if ("agent" not in st.session_state) or (st.session_state.get("_last_key") != google_api_key):
    try:
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=google_api_key,
            temperature=0.2
        )

        st.session_state.agent = create_react_agent(
            model=llm,
            tools=[get_schema_info, execute_sql],
            prompt=tourism_prompt
        )

        st.session_state._last_key = google_api_key
        st.session_state.pop("messages", None)
    except Exception as e:
        st.error(f"Terjadi kesalahan konfigurasi API Key: {e}")
        st.stop()

# =========================
# 8. Chat History Management
# =========================
MAX_HISTORY = 20  # Hanya simpan 20 pesan terakhir

if "messages" not in st.session_state:
    st.session_state.messages = []

if len(st.session_state.messages) > MAX_HISTORY:
    st.session_state.messages = st.session_state.messages[-MAX_HISTORY:]

if reset_button:
    st.session_state.pop("agent", None)
    st.session_state.pop("messages", None)
    st.session_state.pop("last_sql_query", None)
    st.rerun()

# =========================
# 9. Display Past Messages
# =========================
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# =========================
# 10. User Input and Response
# =========================
prompt = st.chat_input("Tanyakan tentang wisata, hotel, restoran, atau event di Bali...")

if prompt:
    # Simpan input user
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        # Format riwayat pesan untuk agent
        messages = [
            HumanMessage(content=m["content"]) if m["role"] == "user" else AIMessage(content=m["content"])
            for m in st.session_state.messages
        ]

        with st.spinner("Sedang mencari informasi... 🌐"):
            response = st.session_state.agent.invoke({"messages": messages})

            if not response or "messages" not in response:
                st.error("Tidak ada jawaban dari AI. Coba ulangi pertanyaan.")
                st.stop()

            # Ambil jawaban terakhir
            answer = response["messages"][-1].content

            # Cek query SQL terakhir yang dijalankan
            if hasattr(st.session_state, "last_sql_query"):
                sql_query = st.session_state.last_sql_query
                del st.session_state.last_sql_query
                st.code(sql_query, language="sql")

    except Exception as e:
        answer = f"Terjadi kesalahan saat memproses pertanyaan: {e}"

    # Tampilkan jawaban AI
    with st.chat_message("assistant"):
        st.markdown(answer)

    # Simpan jawaban AI
    st.session_state.messages.append({"role": "assistant", "content": answer})
