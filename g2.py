import collections


pets = {
    1: {
        "Мухтар": {
            "Вид питомца": "Собака",
            "Возраст питомца": 9,
            "Имя владельца": "Павел"
        }
    },
    2: {
        "Каа": {
            "Вид питомца": "желторотый питон",
            "Возраст питомца": 19,
            "Имя владельца": "Саша"
        }
    }
}

def get_pet(ID):
    
    return pets[ID] if ID in pets.keys() else False

def get_suffix(age):
    
    if 11 <= age % 100 <= 14:
        return "лет"
    elif age % 10 == 1:
        return "год"
    elif age % 10 in [2, 3, 4]:
        return "года"
    else:
        return "лет"

def pets_list():
    
    if not pets:
        print("Список питомцев пуст")
        return
    
    for ID, pet_info in pets.items():
        for klichka, info in pet_info.items():
            vid = info["Вид питомца"]
            age = info["Возраст питомца"]
            owner = info["Имя владельца"]
            suffix = get_suffix(age)
            print(f"{ID}. Это {vid} по кличке \"{klichka}\". Возраст питомца: {age} {suffix}. Имя владельца: {owner}")

def create():
    print(" Добавление нового питомца ")
    
    
    if pets:
        last = collections.deque(pets, maxlen=1)[0]
        new_id = last + 1
    else:
        new_id = 1
    
    
    name = input("Имя владельца: ")
    vid = input("Вид питомца: ")
    age = int(input("Возраст (в годах): "))
    klich = input("Кличка: ")
    
    
    for pet_info in pets.values():
        if klich in pet_info:
            print(f"Питомец с кличкой '{klich}' уже существует!")
            return
    
    
    pets[new_id] = {
        klich: {
            "Вид питомца": vid,
            "Возраст питомца": age,
            "Имя владельца": name
        }
    }
    
    print(f"Питомец успешно добавлен с ID {new_id}!")

def read():
    
    try:
        ID = int(input("Введите ID питомца: "))
    except ValueError:
        print("Ошибка: ID должен быть числом")
        return
    
    pet = get_pet(ID)
    if pet is False:
        print(f"Питомца с ID {ID} не найдено!")
        return
    
    for klichka, info in pet.items():
        vid = info["Вид питомца"]
        age = info["Возраст питомца"]
        owner = info["Имя владельца"]
        suffix = get_suffix(age)
        print(f"Это {vid} по кличке \"{klichka}\". Возраст питомца: {age} {suffix}. Имя владельца: {owner}")

def update():
    
    try:
        ID = int(input("Введите ID питомца для обновления: "))
    except ValueError:
        print("Ошибка: ID должен быть числом")
        return
    
    pet = get_pet(ID)
    if pet is False:
        print(f"Питомца с ID {ID} не найдено!")
        return
    
    
    
    
    for klichka, info in pet.items():
        current_klichka = klichka
        current_vid = info["Вид питомца"]
        current_age = info["Возраст питомца"]
        current_name = info["Имя владельца"]
    
    new_klichka = input(f"Кличка ({current_klichka}): ")
    new_vid = input(f"Вид питомца ({current_vid}): ")
    new_age = input(f"Возраст ({current_age}): ")
    new_name = input(f"Имя владельца ({current_name}): ")
    
    
    updated_klichka = new_klichka if new_klichka else current_klichka
    updated_vid = new_vid if new_vid else current_vid
    updated_age = int(new_age) if new_age else current_age
    updated_name = new_name if new_name else current_name
    
    pets[ID] = {
        updated_klichka: {
            "Вид питомца": updated_vid,
            "Возраст питомца": updated_age,
            "Имя владельца": updated_name
        }
    }
    
    print(f"Информация о питомце с ID {ID} успешно обновлена!")

def delete():
    
    try:
        ID = int(input("Введите ID питомца для удаления: "))
    except ValueError:
        print("Ошибка: ID должен быть числом")
        return
    
    pet = get_pet(ID)
    if pet is False:
        print(f"Питомца с ID {ID} не найдено!")
        return
    
    
    klichka = list(pet.keys())[0]
    confirm = input(f"Вы уверены, что хотите удалить питомца '{klichka}' с ID {ID}? (да/нет): ")
    
    if confirm.lower() == "да":
        del pets[ID]
        print(f"Питомец с ID {ID} успешно удалён!")
    else:
        print("Удаление отменено")

# Главная программа
def main():

    while True:
        print("\nДоступные команды:")
        print("  create - добавить нового питомца")
        print("  read   - посмотреть информацию о питомце")
        print("  update - обновить информацию о питомце")
        print("  delete - удалить питомца")
        print("  list   - показать всех питомцев")
        print("  stop   - выйти из программы")
        
        command = input("\nВведите команду: ").lower()
        
        if command == 'stop':
            print("До свидания!")
            break
        elif command == 'create':
            create()
        elif command == 'read':
            read()
        elif command == 'update':
            update()
        elif command == 'delete':
            delete()
        elif command == 'list':
            print("\n Список всех питомцев ")
            pets_list()
        else:
            print("Неизвестная команда! Попробуйте снова.")


if __name__ == "__main__":
    main()