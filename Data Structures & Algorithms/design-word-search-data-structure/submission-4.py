class TrieNode():
    def __init__(self):
        self.children = {}
        self.is_word = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]

        node.is_word = True

    def search(self, word: str) -> bool:
        found = False

        def search_word(node, i):
            nonlocal found
            #base case
            if i == len(word):
                found = node.is_word
                return

            #sub cases
            if word[i] == ".":
                for key in node.children:
                    search_word(node.children[key], i + 1)    
            elif word[i] in node.children:
                search_word(node.children[word[i]], i + 1)
            
            #return
            return

        search_word(self.root, 0)

        return found
