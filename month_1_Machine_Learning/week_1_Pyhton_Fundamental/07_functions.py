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