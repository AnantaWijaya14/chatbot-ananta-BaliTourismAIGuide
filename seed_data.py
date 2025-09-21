# Sample data untuk Bali Tourism Database
# ======================================
# File ini berisi data awal (seed) yang digunakan untuk mengisi database
# jika tabel masih kosong. Semua data harus konsisten dengan struktur database.

# =========================
# 1. Attractions (Tempat Wisata)
# =========================
def get_seed_attractions():
    """
    Menghasilkan data awal untuk tabel 'attractions'.
    Struktur: name, category, description, location, opening_hours, ticket_price
    """
    return [
        # --- Temple ---
        ("Tanah Lot Temple", "Temple", "Ikon wisata Bali dengan pemandangan sunset indah dan pura di atas batu karang.", "Tabanan", "07:00 - 19:00", 60000),
        ("Uluwatu Temple", "Temple", "Pura di tebing dengan pertunjukan tari Kecak yang memukau dan pemandangan laut yang luas.", "Uluwatu", "07:00 - 19:00", 50000),
        ("Besakih Temple", "Temple", "Pura terbesar dan tertua di Bali yang dikenal sebagai Pura Agung Besakih.", "Karangasem", "07:00 - 18:00", 70000),
        ("Goa Gajah", "Temple", "Situs bersejarah dengan gua berornamen ukiran kuno dan area meditasi.", "Gianyar", "08:00 - 17:00", 50000),
        ("Tirta Empul Temple", "Temple", "Pura dengan sumber mata air suci yang digunakan untuk upacara pembersihan diri.", "Tampaksiring", "07:00 - 18:00", 30000),

        # --- Beach ---
        ("Kuta Beach", "Beach", "Pantai terkenal dengan pasir putih dan spot surfing yang ramai.", "Kuta", "24 Jam", 0),
        ("Jimbaran Beach", "Beach", "Pantai terkenal dengan seafood segar dan pemandangan sunset yang indah.", "Jimbaran", "24 Jam", 0),
        ("Sanur Beach", "Beach", "Pantai dengan ombak tenang, cocok untuk keluarga dan snorkeling.", "Sanur", "24 Jam", 0),
        ("Nusa Dua Beach", "Beach", "Pantai eksklusif dengan resort mewah dan area privat.", "Nusa Dua", "24 Jam", 0),
        ("Padang Padang Beach", "Beach", "Pantai tersembunyi dengan tebing dan spot surfing populer.", "Uluwatu", "24 Jam", 10000),

        # --- Nature & Adventure ---
        ("Mount Batur", "Mountain", "Gunung berapi populer untuk trekking sunrise dengan pemandangan danau yang memukau.", "Bangli", "04:00 - 12:00", 100000),
        ("Mount Agung", "Mountain", "Gunung tertinggi di Bali, populer untuk pendakian dan trekking ekstrem.", "Karangasem", "04:00 - 12:00", 150000),
        ("Gitgit Waterfall", "Nature", "Air terjun alami yang indah di Bali Utara dengan akses mudah.", "Buleleng", "07:00 - 17:00", 20000),
        ("Sekumpul Waterfall", "Nature", "Air terjun kembar yang spektakuler dengan panorama hijau subur.", "Buleleng", "07:00 - 17:00", 25000),

        # --- Museum & Park ---
        ("Bali Museum", "Museum", "Museum sejarah dan budaya Bali dengan koleksi artefak yang lengkap.", "Denpasar", "09:00 - 16:00", 25000),
        ("ARMA Museum", "Museum", "Museum seni tradisional dan modern yang memamerkan karya seniman lokal.", "Ubud", "09:00 - 18:00", 50000),
        ("Bali Safari & Marine Park", "Park", "Kebun binatang modern dengan pertunjukan satwa dan safari malam.", "Gianyar", "09:00 - 17:00", 150000),
        ("Bali Bird Park", "Park", "Taman burung dengan koleksi spesies eksotis dari seluruh dunia.", "Gianyar", "09:00 - 17:00", 150000),
        ("Ayung River Rafting", "Adventure", "Pengalaman arung jeram seru di Sungai Ayung dengan pemandu profesional.", "Ubud", "09:00 - 15:00", 350000),
    ]

# =========================
# 2. Hotels
# =========================
def get_seed_hotels():
    """
    Menghasilkan data awal untuk tabel 'hotels'.
    Struktur: name, location, star_rating, price_per_night, description
    """
    return [
        ("The Legian Bali", "Seminyak", 5, 4500000, "Hotel mewah di pinggir pantai dengan layanan premium dan fasilitas lengkap."),
        ("The Mulia", "Nusa Dua", 5, 8000000, "Hotel bintang lima dengan pemandangan laut spektakuler dan restoran internasional."),
        ("Four Seasons Resort Bali at Sayan", "Ubud", 5, 9500000, "Resort eksklusif dengan villa pribadi di tengah hutan tropis."),
        ("Maya Sanur Resort & Spa", "Sanur", 4, 3500000, "Hotel modern dengan fasilitas spa dan akses langsung ke pantai."),
        ("Alaya Resort Ubud", "Ubud", 4, 2500000, "Resort bernuansa budaya Bali yang dikelilingi persawahan."),
        ("Kuta Paradiso Hotel", "Kuta", 4, 1500000, "Hotel keluarga dengan kolam renang besar dan lokasi strategis dekat pantai."),
        ("Grandmas Plus Hotel", "Seminyak", 3, 500000, "Hotel budget dengan desain modern dan dekat pusat perbelanjaan."),
        ("Capsule Hostel Bali", "Canggu", 2, 150000, "Hostel dengan konsep kapsul untuk backpacker dan traveler muda."),
        ("Aston Denpasar Hotel", "Denpasar", 3, 750000, "Hotel bisnis dengan ruang konferensi dan akses transportasi yang mudah."),
        ("Anantara Uluwatu", "Uluwatu", 5, 5000000, "Hotel mewah di tebing dengan pemandangan laut yang memukau."),
    ]

# =========================
# 3. Restaurants
# =========================
def get_seed_restaurants():
    """
    Menghasilkan data awal untuk tabel 'restaurants'.
    Struktur: name, location, cuisine, price_range, description
    """
    return [
        ("Bebek Bengil", "Ubud", "Balinese", "Rp 50.000 - Rp 200.000", "Restoran terkenal dengan Bebek Crispy khas Bali."),
        ("Mamasan Bali", "Seminyak", "Asian Fusion", "Rp 100.000 - Rp 400.000", "Restoran modern dengan menu Asia kreatif."),
        ("Warung Bambu Indah", "Canggu", "Indonesian", "Rp 30.000 - Rp 150.000", "Warung tradisional dengan suasana pedesaan alami."),
        ("La Plancha", "Seminyak", "Seafood", "Rp 50.000 - Rp 250.000", "Restoran pinggir pantai dengan bean bag warna-warni."),
        ("Naughty Nuri's", "Ubud", "Western", "Rp 80.000 - Rp 250.000", "Restoran terkenal dengan iga bakar dan cocktail."),
        ("Warung Babi Guling Ibu Oka", "Ubud", "Balinese", "Rp 30.000 - Rp 100.000", "Warung populer dengan Babi Guling khas Bali."),
        ("Jimbaran Seafood Cafe", "Jimbaran", "Seafood", "Rp 100.000 - Rp 500.000", "Restoran seafood segar di pinggir pantai."),
        ("Earth Cafe Bali", "Seminyak", "Vegan", "Rp 40.000 - Rp 150.000", "Restoran vegan dengan bahan organik dan sehat."),
        ("Cuca Restaurant", "Jimbaran", "Fine Dining", "Rp 300.000 - Rp 700.000", "Restoran mewah dengan menu kreatif dan unik."),
        ("Locavore", "Ubud", "Fine Dining", "Rp 500.000 - Rp 1.000.000", "Restoran terkenal dengan konsep farm-to-table."),
    ]

# =========================
# 4. Cultural Events
# =========================
def get_seed_cultural_events():
    """
    Menghasilkan data awal untuk tabel 'cultural_events'.
    Struktur: name, location, date, description, ticket_price
    """
    return [
        ("Bali Arts Festival", "Denpasar", "2025-06-15", "Festival tahunan yang menampilkan kesenian dan budaya Bali.", 100000),
        ("Ubud Writers & Readers Festival", "Ubud", "2025-10-10", "Festival internasional yang mempertemukan penulis dan pembaca.", 150000),
        ("Kecak Dance Performance", "Uluwatu", "2025-05-20", "Pertunjukan tari Kecak dengan latar sunset yang memukau.", 50000),
        ("Galungan Festival", "Seluruh Bali", "2025-03-10", "Perayaan keagamaan dengan penjor dan upacara di seluruh Bali.", 0),
        ("Nyepi Day", "Seluruh Bali", "2025-03-29", "Hari raya Nyepi di mana aktivitas dihentikan total selama sehari penuh.", 0),
        ("Makepung Buffalo Race", "Jembrana", "2025-07-20", "Balapan kerbau tradisional khas Bali Barat.", 30000),
        ("Lovina Dolphin Festival", "Lovina", "2025-08-15", "Festival yang merayakan keberadaan lumba-lumba di Lovina.", 40000),
        ("Bali Kite Festival", "Sanur", "2025-07-05", "Festival layang-layang raksasa di pantai Sanur.", 20000),
        ("Ogoh-Ogoh Parade", "Denpasar", "2025-03-28", "Parade ogoh-ogoh yang berlangsung sehari sebelum Nyepi.", 0),
        ("Nusa Dua Light Festival", "Nusa Dua", "2025-12-01", "Festival lampu spektakuler di akhir tahun.", 50000),
    ]

# =========================
# 5. Transportation
# =========================
def get_seed_transportation():
    """
    Menghasilkan data awal untuk tabel 'transportation'.
    Struktur: name, type, price_range, description
    """
    return [
        ("Blue Bird Taxi", "Taxi", "Rp 7.000/km", "Taksi resmi dengan argo di seluruh Bali, aman dan terpercaya."),
        ("Kura-Kura Bus", "Shuttle", "Rp 20.000 - Rp 50.000", "Shuttle bus antar lokasi wisata populer di Bali."),
        ("GrabCar", "Taxi", "Rp 8.000/km", "Layanan taksi online dengan pemesanan via aplikasi."),
        ("Motorbike Rental", "Rental", "Rp 60.000 - Rp 100.000/hari", "Sewa motor harian termasuk helm dan asuransi."),
        ("Car Rental with Driver", "Rental", "Rp 500.000 - Rp 800.000/hari", "Sewa mobil dengan sopir untuk tour harian."),
    ]

# =========================
# 6. Reviews
# =========================
def get_seed_reviews():
    """
    Menghasilkan data awal untuk tabel 'reviews'.
    Struktur: entity_type, entity_id, user_name, rating, comment
    """
    return [
        # --- Attractions ---
        ("attraction", 1, "Samantha", 5, "Pemandangan sunset di Tanah Lot benar-benar memukau!"),
        ("attraction", 6, "David", 4, "Kuta Beach ramai, tapi seru untuk surfing."),
        ("attraction", 11, "Lina", 5, "Trekking di Mount Batur sangat berkesan, pemandangannya luar biasa!"),
        ("attraction", 17, "Yuki", 4, "Bali Safari menyenangkan untuk keluarga, banyak pertunjukan menarik."),

        # --- Hotels ---
        ("hotel", 1, "Michael", 5, "The Legian Bali sangat mewah dan nyaman."),
        ("hotel", 3, "Anna", 5, "Pengalaman menginap yang luar biasa di Four Seasons."),
        ("hotel", 8, "Sarah", 4, "Capsule Hostel bersih dan cocok untuk backpacker."),
        ("hotel", 9, "Ricky", 4, "Aston Denpasar memiliki lokasi strategis dan kamar nyaman."),

        # --- Restaurants ---
        ("restaurant", 1, "Andi", 5, "Bebek Crispy di sini luar biasa enak dan renyah."),
        ("restaurant", 4, "Bella", 4, "Seafood segar dan pemandangan pantai memukau."),
        ("restaurant", 8, "Nina", 5, "Earth Cafe punya menu vegan yang lezat dan sehat."),
    ]
