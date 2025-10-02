# Nama  : Alifa Gustia Rahmi
# NPM   : 237006014
# Kelas : A

from mpi4py import MPI
import numpy as np

def main():
    """
    Tugas 5: Reduce vs Allreduce
    Membedakan operasi agregasi Reduce dan Allreduce.
    """
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    # --- Bagian A: MAX dengan Reduce ---
    # Setiap rank punya nilai yang naik seiring rank: rank * 7 + 3
    my_val = rank * 7 + 3
    # Reduce mengumpulkan semua nilai my_val dan menerapkan operasi MAX
    # Hasilnya hanya tersedia di proses root (0)
    max_val = comm.reduce(my_val, op=MPI.MAX, root=0)
    if rank == 0:
        print(f"[REDUCE-MAX] Nilai maksimum global adalah: {max_val}")
        print("Proses dengan nilai terbesar biasanya rank terakhir (karena fungsi naik vs rank).")

    # --- Bagian B: Rata-rata global via Allreduce ---
    val_for_avg = rank + 1
    # Allreduce menjumlahkan semua val_for_avg, lalu mengirimkan hasilnya ke SEMUA proses
    global_sum = comm.allreduce(val_for_avg, op=MPI.SUM)
    global_avg = global_sum / size
    # Setiap proses bisa mencetak hasilnya
    print(f"[ALLREDUCE-AVG] Rank {rank}: Sum global = {global_sum}, Avg global = {global_avg}")

    # --- Bagian C: Total 1000 bilangan acak/proses via Allreduce ---
    # Seed dibuat unik per rank agar bilangannya berbeda
    rng = np.random.default_rng(seed=12345 + rank)
    nums = rng.random(1000)
    local_sum = float(np.sum(nums)) # Hitung jumlah lokal 
    # Allreduce hanya mengirimkan 1 angka (local_sum) dari tiap proses
    total_sum = comm.allreduce(local_sum, op=MPI.SUM)
    if rank == 0:
        print(f"[ALLREDUCE-SUM] Total dari {1000 * size} bilangan acak: {total_sum:.6f}")

if __name__ == "__main__":
    main()