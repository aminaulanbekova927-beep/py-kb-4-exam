def add_session(sessions, movies, halls):
 if len(movies) == 0:
  print("Фильмов пока нет.")
  return

 if len(halls) == 0:
    print("Кинозалов пока нет.")
    return

 print("Список фильмов:")

 for movie in movies:
    print(
        f"ID: {movie['id']} | "
        f"Название: {movie['title']} | "
        f"Жанр: {movie['genre']}"
    )

 movie_id = int(input("Введите ID фильма: "))

 movie_exists = False

 for movie in movies:
    if movie["id"] == movie_id:
        movie_exists = True
        break

 if movie_exists == False:
    print("Фильм с таким ID не найден.")
    return

 print("Список кинозалов:")

 for hall in halls:
    print(
        f"ID: {hall['id']} | "
        f"Название: {hall['name']}"
    )

 hall_id = int(input("Введите ID кинозала: "))

 hall_exists = False

 for hall in halls:
    if hall["id"] == hall_id:
        hall_exists = True
        break

 if hall_exists == False:
    print("Кинозал с таким ID не найден.")
    return

 date = input("Введите дату: ")

 if date == "":
    print("Дата не может быть пустой.")
    return

 time = input("Введите время: ")

 if time == "":
    print("Время не может быть пустым.")
    return

 session = {
    "id": len(sessions) + 1,
    "movie_id": movie_id,
    "hall_id": hall_id,
    "date": date,
    "time": time
 }

 sessions.append(session)

 print("Сеанс успешно создан.")
def show_sessions(sessions, movies, halls):
 if len(sessions) == 0:
     print('сеансов  пока нет ')
     return

 print("Расписание сеансов:")

 for session in sessions:
    movie_title = ""
    hall_name = ""

    for movie in movies:
        if movie["id"] == session["movie_id"]:
            movie_title = movie["title"]

    for hall in halls:
        if hall["id"] == session["hall_id"]:
            hall_name = hall["name"]

    print(
        f"ID: {session['id']} | "
        f"Фильм: {movie_title} | "
        f"Зал: {hall_name} | "
        f"Дата: {session['date']} | "
        f"Время: {session['time']}"
    )