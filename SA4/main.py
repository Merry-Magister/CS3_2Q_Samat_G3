#coded by Aryann Theodore Millo

from Bragais import Playlist
from Panganiban import Song

def main():
  playlist_name = input("Enter your playlist name: ")
  user_playlist = Playlist(playlist_name)

  print("\n------------------------------")
  print(f"Playlist: {playlist_name}")
  print("------------------------------")

  while True:
    print("\n What do you want to do?")
    print("  • Add - Add to your playlist.")
    print("  • Search - Search for songs, artists, etc.")
    print("  • View all - Displays all songs in the playlist.")
    print("  • Count - Shows your song count.")
    print("  • Remove - Remove songs.")
    print("  • Shuffle - Shuffle playlist.")
    print("  • Exit - Exit program.")

    action = input("\nEnter action: ").lower()

    if action == "add":
      print("\nAdding Song...")
      title = input("Enter song title: ")
      artist = input("Enter the artist: ")
      album = input("Enter the album: ")
      genre = input("Enter the genre: ")
      release = input("Enter the date of release: ")
      add_song = Song(title, artist, album, genre, release)
      user_playlist.add(add_song)
      print(f"Added {title}")

    elif action == "search":
      print(f"\nSearching {playlist_name}...")
      song = input("Enter the song you're looking for: ").lower()
      user_playlist.getBy(song)

    elif action == "view all":
      print("View All Songs:")
      user_playlist.getAll()

    elif action == "count":
      print("\nPlaylist Song Count:")
      user_playlist.count()

    elif action == "remove":
      print("\nRemoving Song...")
      song = input(f"Enter the song you want to remove: ")
      user_playlist.removeBy(song)

    elif action == "shuffle":
      print("\nShuffling Playlist...")
      user_playlist.shuffle()

    elif action == "exit":
      print(f"Exiting {playlist_name}")
      break

    else:
      print("Invalid input! Please choose an action from the list.")

if __name__ == "__main__":
  main()
