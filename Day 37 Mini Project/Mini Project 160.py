#Paginated News Headlines

class HeadlinePaginator:
    def __init__(self, headlines, page_size=3):
        if not headlines:
            raise ValueError("Headline list cannot be empty.")
        self.headlines = headlines
        self.page_size = page_size
        self.current_page = 0

    def __iter__(self):
        return self

    def __next__(self):
        start = self.current_page * self.page_size
        end = start + self.page_size
        if start >= len(self.headlines):
            raise StopIteration
        return self.headlines[start:end]

    def previous(self):
        if self.current_page == 0:
            print("Already at the first page.")
        else:
            self.current_page -= 1

    def next(self):
        if (self.current_page + 1) * self.page_size >= len(self.headlines):
            print("Already at the last page.")
        else:
            self.current_page += 1

    def show_page(self):
        try:
            headlines = next(self)
            print(f"\n--- Page {self.current_page + 1} ---")
            for h in headlines:
                print(h)
        except StopIteration:
            print("No more headlines to display.")


# Sample headlines
headlines = [
    "Breaking: Market hits record high",
    "Sports: Local team wins championship",
    "Weather: Storm expected tomorrow",
    "Tech: New smartphone released",
    "Politics: New policy announced",
    "Health: Tips for a healthy lifestyle",
    "Travel: Top destinations for 2025"
]

paginator = HeadlinePaginator(headlines)

while True:
    paginator.show_page()
    command = input("\nEnter command (n = next, p = previous, q = quit): ").strip().lower()
    
    if command == 'n':
        paginator.next()
    elif command == 'p':
        paginator.previous()
    elif command == 'q':
        print("Exiting paginator.")
        break
    else:
        print("Invalid command.")

