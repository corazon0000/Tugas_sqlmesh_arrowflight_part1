# SQLMesh Data Pipeline (Tugas)

Repo ini berisi **contoh pipeline data sederhana** untuk tugas / latihan.
Tujuannya cuma nunjukin alur data dari **data mentah → dibersihkan → jadi tabel siap pakai**, plus contoh ambil data pakai server.



---

## Gambaran Singkat 

Alurnya kira-kira gini:

1. **Data mentah** ada di folder `raw/`
2. Data itu dibersihkan di **staging**
3. Dari staging dibentuk **tabel akhir (marts)**
4. Tabel akhir bisa:
   - disimpan di DuckDB / DuckLake
   - diambil lewat server (Arrow Flight)

---

## Teknologi yang dipakai

- **SQLMesh** → ngatur model SQL (staging & marts)
- **DuckDB** → database lokal
- **DuckLake** → tempat nyimpen tabel hasil
- **Apache Arrow & Arrow Flight** → kirim data dari server ke client
- **Python & Pandas** → bantu proses data

---

## Struktur Folder

```
.
├── raw/
│   └── file data mentah (csv / json / xml)
│
├── models/
│   ├── staging/
│   │   └── query buat bersihin data dari raw
│   └── marts/
│       └── tabel akhir yang siap dipakai
│
├── ducklake/
│   └── hasil export data ke DuckLake
│
├── pipeline.py
├── config.py
├── flight_server.py
├── flight_client_test.py
```

Folder berikut **tidak ikut repo**:
- `.venv`
- `.cache`
- `__pycache__`

---

## Penjelasan File

### `raw/`
Data mentah apa adanya.

### `models/staging/`
Query SQL buat **bersihin data**.

### `models/marts/`
Query SQL buat **tabel akhir** (siap dipakai).

### `config.py`
Config SQLMesh + DuckDB.

### `pipeline.py`
Script utama:
- baca data mentah
- jalankan SQLMesh
- export ke DuckLake

### `flight_server.py`
Server Arrow Flight buat ambil data.

### `flight_client_test.py`
Client buat test ambil data dari server.

---

## Cara Jalanin

```bash
pip install sqlmesh duckdb pandas pyarrow
python pipeline.py
python flight_server.py
python flight_client_test.py
```

---

## Catatan

Ini cuma **tugas / latihan**.
