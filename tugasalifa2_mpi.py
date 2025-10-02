# Nama  : Alifa Gustia Rahmi
# NPM   : 237006014
# Kelas : A

from mpi4py import MPI

def main():
    """
    Tugas 2: Gather Sederhana
    Mengumpulkan data dari setiap proses ke proses root.
    """
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()

    # Setiap proses menyiapkan nilai datanya sendiri (rank * 5)
    send_val = rank * 5

    # Gather: Setiap proses mengirimkan send_val ke root (0)
    # Root akan mengumpulkan nilai-nilai ini ke dalam sebuah list
    gathered_list = comm.gather(send_val, root=0)

    # Hanya root (rank 0) yang mencetak list hasil pengumpulan
    if rank == 0:
        print(f"Hasil gather di rank 0: {gathered_list}")

if __name__ == "__main__":
    main()