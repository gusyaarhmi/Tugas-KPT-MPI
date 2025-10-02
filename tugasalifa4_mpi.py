# Nama  : Alifa Gustia Rahmi
# NPM   : 237006014
# Kelas : A

from mpi4py import MPI

def main():
    """
    Tugas 4: Scatter, komputasi lokal, Gather, dan agregasi akhir.
    Menghitung total dari hasil komputasi terdistribusi.
    """
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    if size != 4:
        if rank == 0:
            print("Harap jalankan dengan -n 4")
        return

    # 1. Proses 0 menyiapkan data
    data = [5, 10, 15, 20] if rank == 0 else None

    # 2. Scatter data ke semua proses
    x = comm.scatter(data, root=0)

    # 3. Komputasi lokal (setiap proses mengalikan datanya dengan 2)
    local_result = 2 * x

    # 4. Gather hasil komputasi lokal kembali ke root (proses 0)
    kumpul = comm.gather(local_result, root=0)

    # 5. Agregasi akhir di proses 0
    if rank == 0:
        total = sum(kumpul)
        print(f"Data awal di rank 0: {data}")
        print(f"Hasil (x2) per-proses yang dikumpulkan: {kumpul}")
        print(f"Total akhir (penjumlahan di rank 0): {total}") # Ekspektasi: 100

if __name__ == "__main__":
    main()