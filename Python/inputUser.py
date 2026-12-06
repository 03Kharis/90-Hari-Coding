# 1. Input String
data_huruf = input("Masukkan Huruf: ")
print("data =", data_huruf, ", type =", type(data_huruf))

# 2. Input Integer & Float
angka_int = int(input("Masukkan angka bulat: "))
print("Data =", angka_int, ", type =", type(angka_int))

angka_float = float(input("Masukkan angka desimal: "))
print("Data =", angka_float, ", type =", type(angka_float))

# 3. Input Boolean (ketik 0 untuk False, 1 untuk True)
biner = bool(int(input("Masukkan nilai bool (0/1): ")))
print("data =", biner, ", type =", type(biner))