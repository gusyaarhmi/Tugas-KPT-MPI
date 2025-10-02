# Nama: Alifa Gustia Rahmi
# NPM: 237006014
# Kelas: A

from mpi4py import MPI

def main():
    """
    Tugas 1: Scatter Sederhana
    Mendistribusikan elemen list dari proses root ke semua proses.
    """
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    # Pastikan jumlah proses = 4
    if size != 4:
        if rank == 0:
            print("Harap jalankan dengan -n 4")
        return # Menggunakan return untuk keluar jika tidak di main block

    # Proses 0 (root) mendefinisikan data, proses lain data = None
    data = [10, 20, 30, 40] if rank == 0 else None

    # Scatter: root mengirimkan satu potong data ke setiap proses (termasuk dirinya sendiri)
    # data[0] -> rank 0, data[1] -> rank 1, dst.
    recv_data = comm.scatter(data, root=0)

    # Setiap proses mencetak data yang diterimanya
    print(f"Rank {rank} menerima {recv_data}")

if __name__ == "__main__":
    main()