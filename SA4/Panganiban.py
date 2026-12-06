#coded by Xian Gabriel D. Panganiban

class Song:
  def __init__(self, title, artist, album, genre, release"): # make date of release is dd/mm/yyyy format.
    self.title = title; self.artist = artist; self.album = album; self.genre = genre; self.release = release

  def __str__(self):
    return f"{self.title} by {self.artist}"  
  def __repr__(self):
    return self.__str__()

  
