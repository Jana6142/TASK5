from member import member
from staffmember import staffmember
def add_book(library_list, book_name):
    library_list.append(book_name)
    print(f"a book has been added: {book_name}")
library = [] 
member1 = staffmember("nour", "1h6s")
add_book(library, "story")
print(f"staffname: {member1.name}")