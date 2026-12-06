#coded by Aryann Theodore Millo

from Bragais import Playlist
from Panganiban import Song

def main():
  playlist_name = input("Enter your playlist name: ")
  user_playlist = Playlist(playlist_name)

  print("------------------------------")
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
      user_playlist.add()

    elif action == "search":
      print(f"\nSearch {playlist_name}:")
      category = input("What do you want to search for? (title, artist, album): ").lower()
      song = input(f"Search {category}: ").lower()
      user_playlist.getBy(category, song)

    elif action == "view all":
      print("All Songs:")
      user_playlist.getAll()

    elif action == "count":
      print("\nPLaylist Song Count:")
      user_playlist.count()

    elif action == "remove":
      print("\nRemove Song:")
      category = input("What do you want to remove? (title, song, album): ")
      song = input(f"Remove {category}: ")
      user_playlist.removeBy(category, song)

    elif action == "shuffle":
      print("\nShuffling Playlist...")

    elif action == "exit":
      print(f"Exiting {playlist_name}")
      break

    else:
      print("Invalid input! Please choose an action from the list.")

if __name__ == "__main__":
  main()
