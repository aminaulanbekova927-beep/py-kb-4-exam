def add_booking(bookings, sessions, halls):
 if len(sessions) == 0:
  print("Сеансов пока нет.")
  return

 print("Список сеансов:")

 for session in sessions:
    print(
        f"ID: {session['id']} | "
        f"Дата: {session['date']} | "
        f"Время: {session['time']}"
    )

 session_id = int(input("Введите ID сеанса: "))

 selected_session = None

 for session in sessions:
    if session["id"] == session_id:
        selected_session = session
        break

 if selected_session is None:
    print("Сеанс с таким ID не найден.")
    return

 customer_name = input("Введите имя клиента: ")

 if customer_name == "":
    print("Имя клиента не может быть пустым.")
    return

 row = int(input("Введите номер ряда: "))
 seat = int(input("Введите номер места: "))

 hall_id = selected_session["hall_id"]

 selected_hall = None

 for hall in halls:
    if hall["id"] == hall_id:
        selected_hall = hall
        break

 if row < 1 or row > selected_hall["rows"]:
    print("Такого ряда нет.")
    return

 if seat < 1 or seat > selected_hall["seats_per_row"]:
    print("Такого места нет.")
    return

 for booking in bookings:
    if booking["session_id"] == session_id:
        if booking["row"] == row and booking["seat"] == seat:
            print("Это место уже забронировано.")
            return

 booking = {
    "id": len(bookings) + 1,
    "session_id": session_id,
    "customer_name": customer_name,
    "row": row,
    "seat": seat
 }

 bookings.append(booking)

 print("Место успешно забронировано.")
def show_bookings(bookings, sessions):
 if len(bookings) == 0:
  print("Бронирований пока нет.")
  return

 print("Список бронирований:")

 for booking in bookings:
    print(
        f"ID: {booking['id']} | "
        f"Сеанс: {booking['session_id']} | "
        f"Клиент: {booking['customer_name']} | "
        f"Ряд: {booking['row']} | "
        f"Место: {booking['seat']}"
    )
def cancel_booking(bookings):
 if len(bookings) == 0:
  print("Бронирований пока нет.")
  return

 show_bookings(bookings, [])

 booking_id = int(input("Введите ID бронирования для отмены: "))

 for booking in bookings:
    if booking["id"] == booking_id:
        bookings.remove(booking)
        print("Бронирование отменено.")
        return

 print("Бронирование с таким ID не найдено.")