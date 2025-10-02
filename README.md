### Tugas Praktikum - Message Passing Interface (MPI)

### Struktur File

- tugasalifa1_mpi.py: Praktikum 1 - Scatter Sederhana
- tugasalifa2_mpi.py: Praktikum 2 - Gather Sederhana
- tugasalifa3_mpi.py: Praktikum 3 - Scatter + Gather (Kombinasi)
- tugasalifa4_mpi.py: Praktikum 4 - Hitung Jumlah dengan Scatter + Gather
- tugasalifa5_mpi.py: Praktikum 5 - Reduce vs Allreduce

### Prasyarat

Sebelum menjalankan skrip, pastikan lingkungan Anda telah memenuhi syarat berikut:
- Python 3.x
- Implementasi MPI (Contoh: Open MPI atau MPICH)
- Library mpi4py untuk Python. Jika belum terpasang, instal dengan perintah:

```bash
pip install mpi4py
```
### Cara menjalankan program 

Gunakan perintah mpiexec untuk mengeksekusi skrip Python. Format perintah dasarnya adalah:

```bash
mpiexec -n <jumlah_proses> python <nama_file_skrip.py>
```

-n <jumlah_proses>: Menentukan jumlah proses paralel (workers) yang akan dibuat.

### Contoh perintah eksekusi

Berikut adalah contoh perintah untuk menjalankan skrip dengan jumlah proses (p) yang berbeda, sesuai dengan permintaan tugas.

Penting: Beberapa skrip memiliki validasi internal yang mengharuskan jumlah proses tertentu (misalnya, tepat 4 proses). Jika Anda menjalankan dengan jumlah proses yang tidak sesuai, skrip mungkin akan menampilkan pesan error dan berhenti

### Menjalankan dengan 1 Proses (p=1)

```bash
mpiexec -n 1 python tugasalifa2_mpi.py
```

(Catatan: Menjalankan dengan 1 proses berguna untuk tugas seperti tugasalifa2_mpi.py, namun tidak akan berfungsi untuk skrip yang secara spesifik membutuhkan 4 proses).

### Menjalankan dengan 2 Proses (p=2)

```bash
mpiexec -n 2 python tugasalifa2_mpi.py
```

### Menjalankan dengan 4 Proses (p=4)

Jumlah ini adalah yang paling umum digunakan dalam tugas ini, terutama untuk Tugas 1, 3, dan 4.

```bash
# Menjalankan skrip Tugas 1
mpiexec -n 4 python tugasalifa1_mpi.py

# Menjalankan skrip Tugas 3
mpiexec -n 4 python tugasalifa3_mpi.py

# Menjalankan skrip Tugas 4
mpiexec -n 4 python tugasalifa4_mpi.py
```

### Menjalankan dengan 6 Proses (p=6)

```bash
mpiexec -n 6 python tugasalifa2_mpi.py
```

### Menjalankan dengan 8 Proses (p=8)

Dapat mencoba menjalankan skrip yang tidak memiliki batasan jumlah proses, seperti Tugas 2 atau Tugas 5.

```bash
# Menjalankan skrip Tugas 2 dengan 8 proses
mpiexec -n 8 python tugasalifa2_mpi.py

# Menjalankan skrip Tugas 5 dengan 8 proses
mpiexec -n 8 python tugasalifa5_mpi.py
```