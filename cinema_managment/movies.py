def add_movie(movies):
 title = input("Введите название фильма: ")

 if title == "":
    print("Название не может быть пустым")
    return

 genre = input("Введите жанр: ")
 duration = int(input("Введите время фильма: "))

 movie = {
    "id": len(movies) + 1,
    "title": title,
    "genre": genre,
    "duration": duration
 }

 movies.append(movie)
 print("Фильм добавлен")
def show_movies(movies):
 if len(movies) == 0:
  print("Фильмов нет")
  return

 for movie in movies:
    print("ID:", movie["id"])
    print("Название:", movie["title"])
    print("Жанр:", movie["genre"])
    print("Время:", movie["duration"], "минут")
    print()
def delete_movie(movies):
 if len(movies) == 0:
    print("Фильмов нет")
    return

 show_movies(movies)

 movie_id = int(input("Введите ID фильма: "))

 for movie in movies:
    if movie["id"] == movie_id:
        movies.remove(movie)
        print("Фильм удалён")
        return

 print("Фильм не найден")