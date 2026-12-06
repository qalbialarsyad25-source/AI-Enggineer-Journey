# list

games = ["Valo", "GTA", "The Last of Us", "Dota 2"]
print(games)

games[3] = "Silent Hill"
games.append("Elden ring")
games.remove("GTA")

for i in range(4):
    print(games[i])

print()
# Tuple, sama kayak list tapi dia bersifat immutable(gak bisa di manipulasi)

coordinates = (10, 20, 30)

for i in range(3):
    print(coordinates[i])

print()
# Set

genres = {"Action", "RPG", "Romance", "RPG"}

print(genres)
genres.add("Adventure")
genres.remove("Action")
genres.discard("Action") #Fungsinya sama kayak remove, bedanya kalau discard kalau data tidak ditemukan kode tetap jalan

print(genres)
print()

# Dictionary
game = {
    "name": "The Last of Us",
    "release_year": 2019,
    "sales": 45000,
    "is_popular": True
}

print(game["name"])
print(game["sales"])

game["developer"] = "Naughty Dog"

print(game)
print(game.get("name"))
print(game.keys())
print(game.values())
print(game.items())
print()

# Latihan List
games = ["Minecraft", "GTA V", "Valorant", "Dota 2"]
print(games[0])
games[1] = "Roblox"
games.append("Cyberpunk 2077")

print(games)

for i in range(5):
    print(games[i])

print()

for game in games:
    print(game)

print()

# Latihan Tuple dan Set
pemrograman = ("Go", "Java", "Python")
pemrograman2 = {"Python", "Go", "Java", "Python", "Go"}
print(pemrograman)
print(pemrograman2)

# Latihan Dictionary
student = {
    "name": "Praja Wijaya",
    "major": "Teknik Elektro",
    "semester": 1,
    "gpa": 4.00
}

print(student["name"])
student["gpa"] = 3.60
student["university"] = "Universitas Negeri Malang"
print(student)

