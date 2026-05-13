import hashlib

# Penyimpanan data user
database_user = {}

# Fungsi hash password SHA-256
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Registrasi user
def registrasi():
    print("\n=== REGISTRASI USER ===")
    username = input("Masukkan username: ")
    
    if username in database_user:
        print("Username sudah terdaftar!")
        return
    
    password = input("Masukkan password: ")
    
    # Hash password
    hashed_password = hash_password(password)
    
    # Simpan ke database
    database_user[username] = hashed_password
    
    print("\nRegistrasi Berhasil!")
    print("Username :", username)
    print("Hash Password SHA-256 :", hashed_password)

# Login user
def login():
    print("\n=== LOGIN USER ===")
    username = input("Masukkan username: ")
    password = input("Masukkan password: ")
    
    # Hash password input
    hashed_input = hash_password(password)
    
    # Verifikasi login
    if username in database_user:
        if database_user[username] == hashed_input:
            print("\nLogin Berhasil!")
            print("Status : User terverifikasi")
        else:
            print("\nLogin Gagal!")
            print("Status : Password salah")
    else:
        print("\nLogin Gagal!")
        print("Status : Username tidak ditemukan")

# Menu utama
while True:
    print("\n===== MENU =====")
    print("1. Registrasi")
    print("2. Login")
    print("3. Keluar")
    
    pilihan = input("Pilih menu (1/2/3): ")
    
    if pilihan == "1":
        registrasi()
    elif pilihan == "2":
        login()
    elif pilihan == "3":
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak valid!")