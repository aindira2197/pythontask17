class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class Autocomplete:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word

    def autocomplete(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]
        return self._autocomplete_helper(node, prefix)

    def _autocomplete_helper(self, node, prefix):
        words = []
        if node.is_end_of_word:
            words.append(prefix)
        for char, child_node in node.children.items():
            words.extend(self._autocomplete_helper(child_node, prefix + char))
        return words

autocomplete = Autocomplete()
words = ["apple", "app", "banana", "bat", "bar"]
for word in words:
    autocomplete.insert(word)

print(autocomplete.autocomplete("ap"))
print(autocomplete.autocomplete("b"))
print(autocomplete.search("app"))
print(autocomplete.search("batman"))