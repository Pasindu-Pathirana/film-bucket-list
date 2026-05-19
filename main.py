import sqlite3
conn = sqlite3.connect("films.db")

cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS films(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT
            )
            
            """)
conn.commit()



def add():

    print("\nAdd Film")
    print("----------\n")

    add_film = input("Add a Film => ")

    cur.execute("INSERT INTO films(name) VALUES(?)", (add_film,))

    conn.commit()

    print("\nFilm Added Successfully!")
    
def view():
    print("\nFilm List")
    print("----------\n")

    cur.execute("SELECT * FROM films")
    
    films = cur.fetchall()

    if len(films) == 0:
        print("No films Found")

    else:
        for film in films:
            print(f"{film[0]}. {film[1]}")

def remove():
    view()

    film_id = input("\nEnter Film ID to Remove => ")

    cur.execute("DELETE FROM films WHERE id = ?" , (film_id,))
    conn.commit()
    print("\nFilm Removed Successfully !")


while True:
    print("\n*------------------*")
    print("* Film Bucket List *")
    print("*------------------*\n")
    print("MENU\n")

    print("1. Add")
    print("2. Remove")
    print("3. View List")
    print("4. Exit") 

    option = int (input("\nEnter a number => " ))
    "\n"
    if option == 1:
        add()
    
    elif option == 2:
        remove()

    elif option == 3:
        view()

    elif option == 4:
        print("Good Bye !")
        break

    else:
        print("\nInvalied Option")



