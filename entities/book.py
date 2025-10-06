class Book:
    def __init__(self, name, genre, autor):
        self.name = name
        self.genre = genre
        self.autor = autor
        

    @classmethod
    def get_list(cls):
        book = [
            cls("Movi Dick", "Tragedia","Herman Melville"),
            cls("Tom Sawyer", "Infantil","Mark Twain"),
            cls("La Divina Comedia ", "Poema épico"," Dante Alighieri")

        ]
        return book
