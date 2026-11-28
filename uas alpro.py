
# ==========================================
# SISTEM MANAJEMEN PARKIR
# ==========================================

# Tempat menyimpan data kendaraan
data_parkir = []

# Tempat menyimpan akun pengguna
pengguna = {
    "admin": {
        "password": "admin123",
        "role": "admin"
    },
    "user": {
        "password": "user123",
        "role": "user"
    }
}

# Tarif kendaraan
tarif = {
    "Motor": 2000,
    "Mobil": 5000,
    "Bus": 10000
}


# ==========================================
# FUNGSI LOGIN
# ==========================================

def login(role_pilihan):

    if role_pilihan == "admin":
        print("\n===== LOGIN ADMIN =====")
    else:
        print("\n===== LOGIN USER =====")

    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if username in pengguna:
        if pengguna[username]["password"] == password:

            if pengguna[username]["role"] == role_pilihan:
                print("\nLogin berhasil!")
                print("Selamat datang,", username)
                return username, pengguna[username]["role"]

            else:
                print("Akun ini bukan akun", role_pilihan + "!")

        else:
            print("Username atau password salah!")

    else:
        print("Username atau password salah!")

    return None, None


# ==========================================
# FUNGSI TAMBAH PENGGUNA
# ==========================================

def tambah_pengguna(akun, role):

    if role != "admin":
        print("Akses ditolak! Hanya admin yang boleh menambah pengguna.")
        return

    print("\n===== TAMBAH PENGGUNA =====")

    username = input("Buat username: ").strip()

    if username == "":
        print("Username tidak boleh kosong!")
        return

    if username in pengguna:
        print("Username sudah digunakan!")
        return

    password = input("Buat password: ")

    if len(password) < 6:
        print("Password minimal 6 karakter!")
        return

    pengguna[username] = {
        "password": password,
        "role": "user"
    }

    print("Pengguna berhasil ditambahkan!")


# ==========================================
# FUNGSI TAMPILKAN PENGGUNA
# ==========================================

def tampilkan_pengguna(akun, role):

    if role != "admin":
        print("Akses ditolak! Hanya admin yang boleh melihat pengguna.")
        return

    print("\n===== DAFTAR PENGGUNA =====")

    if len(pengguna) == 0:
        print("Belum ada pengguna!")
        return

    nomor = 1

    for username, data in pengguna.items():

        print("\nPengguna ke-", nomor)
        print("Username :", username)
        print("Role     :", data["role"])

        nomor += 1

    print("\nTotal pengguna:", len(pengguna))


# ==========================================
# VALIDASI NAMA PEMILIK
# ==========================================

def validasi_nama(nama):

    nama = nama.strip()

    if nama == "":
        return False

    if not nama.replace(" ", "").isalpha():
        return False

    return True


# ==========================================
# VALIDASI NOMOR PLAT
# ==========================================

def validasi_plat(plat):

    plat = "".join(plat.split()).upper()

    if len(plat) < 5 or len(plat) > 10:
        return False

    if not plat.isalnum():
        return False

    return True


# ==========================================
# FUNGSI TAMBAH KENDARAAN (CREATE)
# ==========================================

def tambah_kendaraan(akun):

    print("\n===== TAMBAH KENDARAAN =====")

    nama = input("Nama pemilik: ").strip()

    if not validasi_nama(nama):
        print("Nama harus berupa kata atau kalimat!")
        return

    plat = input("Nomor plat: ").strip().upper()

    if not validasi_plat(plat):
        print("Nomor plat harus 5-10 karakter!")
        print("Plat hanya boleh berisi huruf dan angka.")
        return

    plat = "".join(plat.split())

    for kendaraan in data_parkir:

        if kendaraan["plat"] == plat:
            print("Nomor plat sudah terdaftar!")
            return

    print("\nJenis Kendaraan")
    print("1. Motor")
    print("2. Mobil")
    print("3. Bus")

    pilihan = input("Pilih jenis kendaraan: ")

    if pilihan == "1":
        jenis = "Motor"

    elif pilihan == "2":
        jenis = "Mobil"

    elif pilihan == "3":
        jenis = "Bus"

    else:
        print("Pilihan tidak valid!")
        return

    try:

        durasi = int(input("Lama parkir (jam): "))

        if durasi <= 0:
            print("Durasi harus lebih dari 0!")
            return

    except ValueError:
        print("Durasi harus berupa angka!")
        return

    biaya = tarif[jenis] * durasi

    kendaraan = {
        "nama": nama,
        "plat": plat,
        "jenis": jenis,
        "durasi": durasi,
        "biaya": biaya,
        "akun": akun
    }

    data_parkir.append(kendaraan)

    print("\nKendaraan berhasil ditambahkan!")
    print("===== STRUK PARKIR =====")
    print("Nama Pemilik :", nama)
    print("Nomor Plat   :", plat)
    print("Jenis        :", jenis)
    print("Durasi       :", durasi, "jam")
    print("Biaya        : Rp", biaya)


# ==========================================
# FUNGSI TAMPILKAN KENDARAAN (READ)
# ==========================================

def tampilkan_kendaraan(akun, role):

    print("\n===== DATA KENDARAAN =====")

    ditemukan = False

    for kendaraan in data_parkir:

        if role == "admin" or kendaraan["akun"] == akun:

            print("\nNama Pemilik :", kendaraan["nama"])
            print("Nomor Plat   :", kendaraan["plat"])
            print("Jenis        :", kendaraan["jenis"])
            print("Durasi       :", kendaraan["durasi"], "jam")
            print("Biaya        : Rp", kendaraan["biaya"])

            ditemukan = True

    if not ditemukan:
        print("Belum ada data kendaraan!")


# ==========================================
# FUNGSI CARI KENDARAAN
# ==========================================

def cari_kendaraan(akun, role):

    print("\n===== CARI KENDARAAN =====")

    plat = input("Masukkan nomor plat: ")
    plat = "".join(plat.split()).upper()

    for kendaraan in data_parkir:

        if kendaraan["plat"] == plat:

            if role == "admin" or kendaraan["akun"] == akun:

                print("\nKendaraan ditemukan!")
                print("Nama Pemilik :", kendaraan["nama"])
                print("Nomor Plat   :", kendaraan["plat"])
                print("Jenis        :", kendaraan["jenis"])
                print("Durasi       :", kendaraan["durasi"], "jam")
                print("Biaya        : Rp", kendaraan["biaya"])

                return

    print("Kendaraan tidak ditemukan!")


# ==========================================
# FUNGSI UPDATE KENDARAAN (UPDATE)
# ==========================================

def update_kendaraan(akun, role):

    if role != "admin":
        print("Akses ditolak! Hanya admin yang boleh update.")
        return

    print("\n===== UPDATE KENDARAAN =====")

    plat = input("Masukkan nomor plat: ")
    plat = "".join(plat.split()).upper()

    for kendaraan in data_parkir:

        if kendaraan["plat"] == plat:

            print("\n1. Ubah nama pemilik")
            print("2. Ubah jenis kendaraan")
            print("3. Ubah durasi parkir")

            pilihan = input("Pilih: ")

            if pilihan == "1":

                nama = input("Nama baru: ").strip()

                if not validasi_nama(nama):
                    print("Nama harus berupa kata atau kalimat!")
                    return

                kendaraan["nama"] = nama

            elif pilihan == "2":

                print("1. Motor")
                print("2. Mobil")
                print("3. Bus")

                jenis = input("Pilih jenis baru: ")

                if jenis == "1":
                    kendaraan["jenis"] = "Motor"

                elif jenis == "2":
                    kendaraan["jenis"] = "Mobil"

                elif jenis == "3":
                    kendaraan["jenis"] = "Bus"

                else:
                    print("Pilihan tidak valid!")
                    return

            elif pilihan == "3":

                try:

                    durasi = int(input("Durasi baru: "))

                    if durasi <= 0:
                        print("Durasi harus lebih dari 0!")
                        return

                    kendaraan["durasi"] = durasi

                except ValueError:
                    print("Input harus berupa angka!")
                    return

            else:
                print("Pilihan tidak valid!")
                return

            kendaraan["biaya"] = (
                tarif[kendaraan["jenis"]] *
                kendaraan["durasi"]
            )

            print("Data berhasil diperbarui!")
            return

    print("Nomor plat tidak ditemukan!")


# ==========================================
# FUNGSI HAPUS KENDARAAN (DELETE)
# ==========================================

def hapus_kendaraan(akun, role):

    if role != "admin":
        print("Akses ditolak! Hanya admin yang boleh menghapus.")
        return

    print("\n===== HAPUS KENDARAAN =====")

    plat = input("Masukkan nomor plat: ")
    plat = "".join(plat.split()).upper()

    for kendaraan in data_parkir:

        if kendaraan["plat"] == plat:

            konfirmasi = input(
                "Yakin ingin menghapus? (y/n): "
            ).lower()

            if konfirmasi == "y":

                data_parkir.remove(kendaraan)
                print("Data berhasil dihapus!")

            else:
                print("Penghapusan dibatalkan!")

            return

    print("Nomor plat tidak ditemukan!")


# ==========================================
# FUNGSI TOTAL PENDAPATAN
# ==========================================

def total_pendapatan(akun, role):

    if role != "admin":
        print("Akses ditolak! Hanya admin yang boleh melihat pendapatan.")
        return

    total = 0

    for kendaraan in data_parkir:
        total += kendaraan["biaya"]

    print("\n===== TOTAL PENDAPATAN =====")
    print("Total pendapatan: Rp", total)


# ==========================================
# MENU ADMIN
# ==========================================

def menu_admin(akun):

    while True:

        print("\n===== MENU ADMIN =====")
        print("1. Tambah Pengguna")
        print("2. Tampilkan Pengguna")
        print("3. Tambah Kendaraan")
        print("4. Tampilkan Semua Kendaraan")
        print("5. Cari Kendaraan")
        print("6. Update Kendaraan")
        print("7. Hapus Kendaraan")
        print("8. Total Pendapatan")
        print("9. Logout")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_pengguna(akun, "admin")

        elif pilihan == "2":
            tampilkan_pengguna(akun, "admin")

        elif pilihan == "3":
            tambah_kendaraan(akun)

        elif pilihan == "4":
            tampilkan_kendaraan(akun, "admin")

        elif pilihan == "5":
            cari_kendaraan(akun, "admin")

        elif pilihan == "6":
            update_kendaraan(akun, "admin")

        elif pilihan == "7":
            hapus_kendaraan(akun, "admin")

        elif pilihan == "8":
            total_pendapatan(akun, "admin")

        elif pilihan == "9":
            print("Admin berhasil logout!")
            break

        else:
            print("Pilihan tidak valid!")


# ==========================================
# MENU USER
# ==========================================

def menu_user(akun):

    while True:

        print("\n===== MENU USER =====")
        print("1. Tambah Kendaraan")
        print("2. Tampilkan Kendaraan Saya")
        print("3. Cari Kendaraan Saya")
        print("4. Logout")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_kendaraan(akun)

        elif pilihan == "2":
            tampilkan_kendaraan(akun, "user")

        elif pilihan == "3":
            cari_kendaraan(akun, "user")

        elif pilihan == "4":
            print("User berhasil logout!")
            break

        else:
            print("Pilihan tidak valid!")


# ==========================================
# PROGRAM UTAMA
# ==========================================

while True:

    print("\n================================")
    print("     SISTEM MANAJEMEN PARKIR")
    print("================================")
    print("1. Login")
    print("2. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":

        print("\n===== PILIH JENIS LOGIN =====")
        print("1. Login Admin")
        print("2. Login User")

        pilihan_login = input("Pilih jenis login: ")

        if pilihan_login == "1":
            akun, role = login("admin")

            if role == "admin":
                menu_admin(akun)

        elif pilihan_login == "2":
            akun, role = login("user")

            if role == "user":
                menu_user(akun)

        else:
            print("Pilihan login tidak valid!")

    elif pilihan == "2":

        print("Terima kasih telah menggunakan sistem!")
        break

    else:
        print("Pilihan tidak valid!")
