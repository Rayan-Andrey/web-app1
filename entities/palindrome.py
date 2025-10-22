class Palindrome:
    def __init__(self,phrase):
        self.phrase = phrase

    def is_palindrome(self) -> bool:
        #logica para determinar un palindromo
        normalize_phrase = ''.join(e for e in  self.phrase if e.isalnum()).lower()
        if normalize_phrase  == normalize_phrase [::-1]:
            return True
        else:
            return False