def add_hall(halls):
 name = input("Введите название зала: ")

 if name == "":
    print("Название зала не может быть пустым.")
    return

 rows = int(input("Введите количество рядов: "))
 seats_per_row = int(input("Введите количество мест в ряду: "))

 if rows <= 0 or seats_per_row <= 0:
    print("Количество рядов и мест должно быть положительным.")
    return

 hall = {
    "id": len(halls) + 1,
    "name": name,
    "rows": rows,
    "seats_per_row": seats_per_row
 }

 halls.append(hall)

 print("Кинозал успешно добавлен.")
def show_halls(halls):
 if len(halls) == 0:
  print("Кинозалов пока нет.")
  return

 print("Список кинозалов:")

 for hall in halls:
    capacity = hall["rows"] * hall["seats_per_row"]

    print(
        f"ID: {hall['id']} | "
        f"Название: {hall['name']} | "
        f"Рядов: {hall['rows']} | "
        f"Мест в ряду: {hall['seats_per_row']} | "
        f"Вместимость: {capacity}"
    )