import random
class Tombola:
    def __init__(self,num_a,num_b,num_c):
        self.num_a = num_a
        self.num_b = num_b
        self.num_c = num_c

    def tienes_suerte(self) -> bool:
        #checar el numero de la suerte
        numero_suerte = random.randint(1,1)
        if numero_suerte  == self.num_a or numero_suerte  == self.num_b or numero_suerte  == self.num_c  :
            return True
        else:
            return False