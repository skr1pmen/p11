# Задание 1 (1 проба)
# file = open("user_data.txt", "a", encoding="utf-8")
# file.write("\n" + input("Введи что-то: "))
# # file.write(f'\n {input("Введи что-то: ")}')
# file.close()

#Задание 1 (2 проба (with))
# with open("user_data.txt", "a", encoding="utf-8") as file:
#     file.write(f"\n{input('Введи что-то: ')}")

# Чтение файлов
# with open("user_data.txt", "r", encoding="utf-8") as file:
#     # print(file.read())
#     # print(file.readline())
#     print(file.readlines())
def registration():
    login = input("Введите логин для регистрации: ")
    region = input("Выберите ваш регион (ru, en): ")

    try:
        if region != "ru" and region != "en":
            raise Exception
    except Exception as error:
        print("Вы выбрали не корректный регион!")
        return

    with open(f"configs/{login}.txt", "w", encoding="utf-8") as user_data:
        user_data.write(f"{login}\n{region}")
        print("Регистрация прошла успешно!")
    return


def authorization():
    login = input("Введите логин для авторизации: ")

    try:
        with open(f"configs/{login}.txt", "r", encoding="utf-8") as user_data:
            # print(user_data.read())
            print(f"Логин: {user_data.readlines()[0]}\nРегион: {user_data.readlines()[1]}")
    except FileNotFoundError:
        print("Пользователь не найден!")
    except Exception as error:
        print(error)
    return

def main():
    while True:
        print("1)Регистрация\n2)Авторизация\n3)Выход")
        action = input("Выберите действие: ")

        if action == "1":
            registration()
        elif action == "2":
            authorization()
        else:
            break

if __name__ == '__main__':
    main()