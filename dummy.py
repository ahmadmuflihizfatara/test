# generator_password.py
import random
import string

def buat_password(panjang=16):
    """Fungsi dummy untuk menggenerate password acak."""
    karakter = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(karakter) for i in range(panjang))
    return password

if __name__ == "__main__":
    print("=== Program Latihan Git ===")
    print(f"Password acak Anda: {buat_password()}")
    print("---------------------------")
    print("Perubahan ini siap di-add, di-commit, dan di-push!")