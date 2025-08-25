#Circular Playlist Navigator

class InfinitePlaylist:
    def __init__(self, songs):
        if not songs:
            raise ValueError("Playlist cannot be empty.")
        self.songs = songs
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.songs):
            self.index = 0  # loop back to start
        song = self.songs[self.index]
        self.index += 1
        return song



songs = [
    "Song A",
    "Song B",
    "Song C"
]

playlist = InfinitePlaylist(songs)

print("Now Playing:")
count = 0
for track in playlist:
    print(track)
    count += 1
    if count == 10:
        break
