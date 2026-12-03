class PhotoAlbum:
    def __init__(self, pages: int):
        self.pages = pages
        self.photos = [[] for _ in range(self.pages)]

    @classmethod
    def from_photos_count(cls, photos_count: int):
        pages_count = 1
        if photos_count % 4 == 0 and photos_count > 0:
            pages_count = 0
            pages_count += photos_count // 4
        else:
            if photos_count // 4 == 0:
                pages_count += photos_count // 4
            else:
                pages_count += int(photos_count / 4)
        return cls(pages_count)


    def add_photo(self, label: str):
        for page in range(self.pages):
            if len(self.photos[page]) == 4:
                continue
            for item in range(4):
                self.photos[page].append(label)
                return f"{label} photo added successfully on page {page + 1} slot {self.photos[page].index(label) + 1}"
        return "No more free slots"

    def display(self):
        result = []
        result.append("-----------")
        for page in range(self.pages):
            result.append(" ".join(["[]"] * len(self.photos[page])))
            result.append("-----------")
        return "\n".join(result)

album = PhotoAlbum(2)

print(album.add_photo("baby"))
print(album.add_photo("first grade"))
print(album.add_photo("eight grade"))
print(album.add_photo("party with friends"))
print(album.photos)
print(album.add_photo("prom"))
print(album.add_photo("wedding"))
print(album.display())