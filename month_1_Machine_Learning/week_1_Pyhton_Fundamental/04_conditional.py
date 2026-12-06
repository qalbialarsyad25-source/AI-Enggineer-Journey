sales = int(input("Masukkan sales: "))
umur = int(input("Masukkan umur: "))
rating = int(input("Masukkan rating: "))

if sales >= 200:
    print("Sangat Populer")
elif sales >= 100:
    print("Populer")
elif sales >= 50:
    print("Cukup populer")
else:
    print("Kurang populer")

if umur >= 18:
    print("Dewasa")
else:
    print("Belum Dewasa")

if sales >= 100 and rating >= 7:
    print("Kondisi terpenuhi")
else:
    print("Kondisi tidak terpenuhi")

if sales >= 100:
    print("Populer")
elif sales >= 200:
    print("Sangat populer")