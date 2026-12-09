def show_game():
    print("Elden Ring")
    print("Resident Evil")

show_game()

# Functions dengan parameter

def show_game2(name):
    print(f"Game yang sedang anda mainkan {name}")

show_game2("Elden Ring Nightreign")
show_game2("Red Redemption 2")
show_game2("The Last of Us")

# Functions dengan banyak parameter

def show_game3(nama, tahun, harga):
    print(f"Nama game {nama} rilis pada {tahun} dan memiliki harga {harga}")

show_game3("The Last of Us", 2019, 450000)

# Function with return

def calculate_total(a, b):
    result = a + b
    return result

total = calculate_total(30, 30)

print(total)

# Function with default parameter

def show_game4(nama, tahun_rilis=2019):
    print(f"Nama game yang anda mainkan adalah {nama}")
    print(f"Rilis pada tahun {tahun_rilis}")

show_game4("The Last of Us")
show_game4("The Last of Us Part II", 2022)

# Memanggil Function dengan Function lain
def calculate_sales(a, b):
    return a + b

def display_sales(total):
    print(f"Total Sales: {total}")

sales = calculate_sales(30, 20)
display_sales(sales)

# Latihan Call function dengan function lain

def nama_game(nama):
    return f"Game Steam {nama}"

def display_nama(display_nama):
    print(f"Game yang sedang anda mainkan {display_nama}")

nama = nama_game("The Last Of Us")
display_nama(nama)

def nama_game2(nama, tahun):
    return f"Game Steam {nama}, tahun {tahun}"

def display_nama2(display_nama):
    print(f"Game yang sedang anda mainkan {display_nama}")

nama = nama_game2("The Last Of Us", 2019)
display_nama2(nama)

# Latihan Function and Parameters

def greet():
    print(f"Welcome to python programming")

for i in range(2):
    greet()

def show_game5(name, release_year, sales):
    print(f"Name : {name}")
    print(f"Release Year : {release_year}")
    print(f"Sales : {sales}")

show_game5("The Last Of Us", 2022, 490000)

def calculate_sales(sales_na, sales_nu):
    result = sales_na + sales_nu
    return result

total_sales = calculate_sales(33.5, 15.5)
print(total_sales)
print(calculate_sales(5, 5))

