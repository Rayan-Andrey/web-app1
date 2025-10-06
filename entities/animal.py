class Animal: 
    def __init__(self, name, color):
        self.name = name
        self.color = color
    
    @classmethod
    def get_list(cls):
        animal=[
            cls("Aguilas","Blanco"),
            cls("Saltamontes","Verde"),
            cls("Perico","Rojo"),

        ]
        return animal
