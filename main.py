# Music Tracker Application 
# Student Name = Sude Helin Mete
# Student ID = P507296
# Introdaction to Programming IY499
# This program allows users to add, search, sort, and manage songs.
# Users can also create and manage a simple playlist.
# The program uses functions, data structures, file handling, searching and sorting,
# and includes error handling for user inputs.



# list to store all songs
songs = []

# list to store playlist songs
playlist = []


# function to add a new song
def add_song():
    try:
        name = input("Enter song name: ")
        artist = input("Enter artist name: ")
        rating = int(input("Enter rating (1-10): "))

        # check if rating is in valid range
        if rating < 1 or rating > 10:
            print("Rating must be between 1 and 10")
            return

        # create song as dictionary
        song = {
            "name": name,
            "artist": artist,
            "rating": rating
        }

        songs.append(song)  # add to list
        print("Song added successfully!")

    except ValueError:
        # if user enters wrong type (like text instead of number)
        print("Invalid input!")


# function to show all songs
def view_songs():
    if not songs:
        print("No songs available.")
        return

    print("\n--- Song List ---")
    for i, song in enumerate(songs, start=1):
        print(f"{i}. {song['name']} - {song['artist']} (Rating: {song['rating']})")


# function to search songs by name
def search_song():
    keyword = input("Enter song name to search: ").lower()

    found = False  # to check if song exists

    for song in songs:
        if keyword in song["name"].lower():
            print(f"Found: {song['name']} - {song['artist']} (Rating: {song['rating']})")
            found = True

    if not found:
        print("Song not found.")


# function to sort songs by rating
def sort_songs():
    if not songs:
        print("No songs to sort.")
        return

    # sort highest rating first
    songs.sort(key=lambda x: x["rating"], reverse=True)
    print("Songs sorted by rating.")

# function to calculate average rating
def average_rating():
    if not songs:
        print("No songs available.")
        return

    total = sum(song["rating"] for song in songs)
    avg = total / len(songs)

    print(f"Average rating: {avg:.2f}")



# function to create new playlist
def create_playlist():
    global playlist  # reset playlist
    playlist = []
    print("New playlist created.")


# function to add song to playlist
def add_to_playlist():
    if not songs:
        print("No songs available.")
        return

    view_songs()  # show songs first

    try:
        choice = int(input("Select song number to add: "))

        # check if number is valid
        if 1 <= choice <= len(songs):
            playlist.append(songs[choice - 1])
            print("Song added to playlist.")
        else:
            print("Invalid choice.")

    except:
        print("Invalid input.")


# function to show playlist
def view_playlist():
    if not playlist:
        print("Playlist is empty.")
        return

    print("\n--- Playlist ---")
    for i, song in enumerate(playlist, start=1):
        print(f"{i}. {song['name']} - {song['artist']} (Rating: {song['rating']})")
# function to delete a song
def delete_song():
    if not songs:
        print("No songs available.")
        return

    view_songs()

    try:
        choice = int(input("Select song number to delete: "))

        if 1 <= choice <= len(songs):
            removed = songs.pop(choice - 1)
            print(f"{removed['name']} deleted.")
        else:
            print("Invalid choice.")

    except:
        print("Invalid input.")

# function to save songs into file
def save_to_file():
    with open("songs.txt", "w") as file:
        for song in songs:
            file.write(f"{song['name']},{song['artist']},{song['rating']}\n")

    print("Songs saved to file.")


# function to load songs from file
def load_from_file():
    try:
        with open("songs.txt", "r") as file:
            songs.clear()  # clear old data

            for line in file:
                name, artist, rating = line.strip().split(",")

                songs.append({
                    "name": name,
                    "artist": artist,
                    "rating": int(rating)
                })

        print("Songs loaded from file.")

    except FileNotFoundError:
        print("File not found.")


# function to show menu
def show_menu():
    print("\n--- Music Tracker ---")
    print("1. Add Song")
    print("2. View Songs")
    print("3. Search Song")
    print("4. Sort Songs")
    print("5. Create Playlist")
    print("6. Add Song to Playlist")
    print("7. View Playlist")
    print("8. Save to File")
    print("9. Load from File")
    print("10. Exit")
    print("11. Average Rating")
    print("12. Delete Song")


# main loop (program runs continuously)
while True:
    show_menu()

    choice = input("Enter your choice: ")

    if choice == "1":
        add_song()
    elif choice == "2":
        view_songs()
    elif choice == "3":
        search_song()
    elif choice == "4":
        sort_songs()
    elif choice == "5":
        create_playlist()
    elif choice == "6":
        add_to_playlist()
    elif choice == "7":
        view_playlist()
    elif choice == "8":
        save_to_file()
    elif choice == "9":
        load_from_file()
    elif choice == "10":
        print("Exiting program...")
        break
    elif choice == "11":
        average_rating()
    elif choice == "12":
        delete_song()
    else:
        print("Invalid choice.")
        