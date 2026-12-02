
# Custom Exception
class UmurTidakValidError(Exception):
    pass


class UmurTerlaluMudaError(Exception):
    pass


class UmurTerlaluTuaError(Exception):
    pass


class AkunTidakDiizinkanError(Exception):
    pass


# Fungsi validasi umur
def set_umur(umur):

    if umur < 0:
        raise UmurTidakValidError(
            "Umur tidak boleh negatif!"
        )

    if umur < 5:
        raise UmurTerlaluMudaError(
            "Umur terlalu muda! Minimal umur adalah 5 tahun."
        )

    if umur > 100:
        raise UmurTerlaluTuaError(
            "Umur terlalu tua! Maksimal umur adalah 100 tahun."
        )

    return umur


# Fungsi daftar akun
def daftar_akun(umur):

    if umur < 18:
        raise AkunTidakDiizinkanError(
            "Pembuatan akun ditolak! Umur minimal 18 tahun."
        )

    return "Akun berhasil dibuat."


# Program utama
if __name__ == "__main__":

    while True:

        try:
            u = int(input("Masukkan umur: "))

            umur = set_umur(u)

        except ValueError:
            print("Input harus berupa bilangan bulat!")

        except UmurTidakValidError as e:
            print(e)

        except UmurTerlaluMudaError as e:
            print(e)

        except UmurTerlaluTuaError as e:
            print(e)

        else:
            print("Umur berhasil disimpan:", umur)

            try:
                print(daftar_akun(umur))

            except AkunTidakDiizinkanError as e:
                print(e)
