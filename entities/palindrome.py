class Palindrome:
    def __init__(self,phrase):
        self.phrase = phrase

    def is_palindrome(self) -> bool:
        #logica para determinar un palindromo
        if self.phrase == 'palindrome':
            return True
        else:
            return False