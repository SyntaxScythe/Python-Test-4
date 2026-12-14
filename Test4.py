class library:
    
    
    def __init__(self, borrow):
        self.borrow = borrow
    
    def show(self):
        print(self.borrow, "can be borrow")

book = library("Harry Potter")

book.show()