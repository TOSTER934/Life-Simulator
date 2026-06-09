money = 200
tired = 0
work = "bezrab"
zarb = 0
june = 2

print("========== Выбор действий: ==========")
print("1 - Работа")

choise = int(input(""))

if choise == 1:
    print("========== Вакансии: ==========")
    print("1 - IT")
    print("===============================")

choise2 = int(input(""))

if choise2 == 1:
    work = "IT"
    print("Вы устроились на работу:", work, "!")

while True:

    action = input("Enter = работать / q = выход: ")

    if action == "q":
        break

    if work == "IT":
        zarplata = 49
        money += zarplata
        zarb += zarplata
        tired += 9
        june += 1

        print(june, "Июня вы заработали:", "$", zarplata)

    if tired > 100:
        print("Вы устали")
        break

print("Ваши деньги:", "$", money)
print("Заработанно:", "$", zarb)