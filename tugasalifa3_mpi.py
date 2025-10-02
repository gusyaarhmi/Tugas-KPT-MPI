# Nama  : Alifa Gustia Rahmi
# NPM   : 237006014
# Kelas : A

from mpi4py import MPI

def main():
    """
    Tugas 3: Kombinasi Scatter dan Gather
    Mendistribusikan data, melakukan komputasi lokal, lalu mengumpulkan hasilnya.
    """
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    if size != 4:
        if rank == 0:
            print("Harap jalankan dengan -n 4")
        return

    # Ganti list ini untuk pengujian kedua
    # Input pertama: [1, 2, 3, 4]
    # Input kedua: [2, 4, 6, 8]
    data = [2, 4, 6, 8] if rank == 0 else None

    # 1. Scatter data
    x = comm.scatter(data, root=0)

    # 2. Komputasi lokal (menghitung kuadrat)
    y = x * x

    # 3. Gather hasil
    hasil = comm.gather(y, root=0)

    if rank == 0:
        print(f"Input: {data}")
        print(f"Output: {hasil}")

if __name__ == "__main__":
    main()