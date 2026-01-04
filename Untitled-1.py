class LibraryItem:
    def __init__(self, title, author, year_published):
        self.title = title
        self.author = author
        self.year_published = year_published
        # Başında tek alt çizgi (_) olması bunun 'private' olduğunu belirtir.
        self._is_borrowed = False
        class LibraryItem:
    def __init__(self, title, author, year_published):
        self.title = title
        self.author = author
        self.year_published = year_published
        self._is_borrowed = False  # Başlangıçta kimse ödünç almamış

    def borrow_item(self):
        if self._is_borrowed == True:
            return "This item is already borrowed"
        else:
            self._is_borrowed = True
            return "Item borrowed successfully"
        class Book(LibraryItem):
    def __init__(self, title, author, year_published, num_pages, genre):
        # Önce ana sınıfın (LibraryItem) özelliklerini yüklüyoruz:
        super().__init__(title, author, year_published)
        
        # Sonra kitaba özel özellikleri ekliyoruz:
        self.num_pages = num_pages
        self.genre = genre

    def read_chapter(self, chapter_num):
        # İstenen formatta metni döndürüyoruz
        return f"Reading chapter {chapter_num} of {self.title}"
    class Magazine(LibraryItem):
    def __init__(self, title, author, year_published, issue_number, month):
        # Ana sınıfı çağırıyoruz
        super().__init__(title, author, year_published)
        
        # Dergiye özel özellikleri ekliyoruz
        self.issue_number = issue_number
        self.month = month

    def get_issue_info(self):
        # İstenen format: "Issue #Sayi Ay Yıl"
        return f"Issue #{self.issue_number} {self.month} {self.year_published}"



## 🐳 Docker Instructions

To run this project using Docker, follow these steps:

### 1. Build the Docker Image
Run the following command in the root directory of the project:

```bash
docker build -t vibecoding-app .

    