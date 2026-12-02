class PrefixTree:

    def __init__(self):
        self.d = {}


    def insert(self, word: str) -> None:
        curr = self.d
        for char in word:
            if char in curr:
                curr = curr[char]
            else:
                curr[char] = {}
                curr = curr[char]
        curr["car"] = "car"


    def search(self, word: str) -> bool:
        curr = self.d
        for char in word:
            if char in curr:
                curr = curr[char]
            else:
                return False
        return "car" in curr
        

    def startsWith(self, prefix: str) -> bool:
        curr = self.d
        for char in prefix:
            if char in curr:
                curr = curr[char]
            else:
                return False
        return True
        
        