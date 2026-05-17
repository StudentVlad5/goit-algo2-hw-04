class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    """Базовий клас префіксного дерева (Trie)"""
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        """Метод для вставки слова в дерево"""
        if not isinstance(word, str):
            raise TypeError("Слово має бути рядком (str)")
        
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def _collect_all_words(self, node, current_word, words_list):
        """Допоміжний рекурсивний метод для збору всіх слів, починаючи з вузла"""
        if node.is_end_of_word:
            words_list.append(current_word)
        
        for char, next_node in node.children.items():
            self._collect_all_words(next_node, current_word + char, words_list)


class Homework(Trie):
    """Клас, що успадковує Trie та реалізує додаткові методи"""

    def has_prefix(self, prefix: str) -> bool:
        """
        Перевіряє, чи є в дереві слова із заданим префіксом.
        Повертає: bool (True/False)
        """
        # Валідація вхідних даних
        if not isinstance(prefix, str):
            raise TypeError(f"Параметр 'prefix' має бути рядком (str), отримано {type(prefix)}")
        
        # Якщо префікс порожній, вважаємо, що будь-яке слово йому відповідає (якщо дерево не порожнє)
        if not prefix:
            return len(self.root.children) > 0

        node = self.root
        # Спускаємось по дереву по символах префікса
        for char in prefix:
            if char not in node.children:
                return False  # Якщо якогось символу немає - такого префікса не існує
            node = node.children[char]
        
        # Якщо ми пройшли весь префікс, значить у дереві є хоча б одна гілка з ним
        return True

    def count_words_with_suffix(self, pattern: str) -> int:
        """
        Підраховує кількість слів, що закінчуються заданим шаблоном (суфіксом).
        Повертає: int
        """
        # Валідація вхідних даних
        if not isinstance(pattern, str):
            raise TypeError(f"Параметр 'pattern' має бути рядком (str), отримано {type(pattern)}")

        # Збираємо всі слова, які наразі є в нашому дереві
        all_words = []
        self._collect_all_words(self.root, "", all_words)

        # Фільтруємо та рахуємо слова, що закінчуються на pattern
        count = 0
        for word in all_words:
            if word.endswith(pattern):
                count += 1
                
        return count



if __name__ == "__main__":
    print("--- Створення префіксного дерева Homework ---")
    trie = Homework()
    
    # Додаємо тестові слова
    words = ["apple", "app", "apricot", "banana", "cat", "bat", "homeword", "homework"]
    for w in words:
        trie.insert(w)
    print(f"Додано слова: {words}\n")

    # 1. Тестування методу has_prefix
    print("=== Тест методу has_prefix ===")
    print(f"Чи є слова з префіксом 'app'? -> {trie.has_prefix('app')}")       # True
    print(f"Чи є слова з префіксом 'ban'? -> {trie.has_prefix('ban')}")       # True
    print(f"Чи є слова з префіксом 'dog'? -> {trie.has_prefix('dog')}")       # False
    print(f"Чи є слова з префіксом '' (порожній)? -> {trie.has_prefix('')}\n") # True

    # 2. Тестування методу count_words_with_suffix
    print("=== Тест методу count_words_with_suffix ===")
    print(f"Кількість слів, що закінчуються на 'ple': -> {trie.count_words_with_suffix('ple')}") # 1 (apple)
    print(f"Кількість слів, що закінчуються на 'at':  -> {trie.count_words_with_suffix('at')}")  # 2 (cat, bat)
    print(f"Кількість слів, що закінчуються на 'p':   -> {trie.count_words_with_suffix('p')}")   # 1 (app)
    print(f"Кількість слів, що закінчуються на 'xyz': -> {trie.count_words_with_suffix('xyz')}\n") # 0

    # 3. Тестування опрацювання помилок введення
    print("=== Тест обробки некоректних даних ===")
    try:
        print("Передаємо число замість префіксу...")
        trie.has_prefix(123)
    except TypeError as e:
        print(f"Успішно перехоплено помилку: {e}")

    try:
        print("Передаємо список замість суфіксу...")
        trie.count_words_with_suffix(["at"])
    except TypeError as e:
        print(f"Успішно перехоплено помилку: {e}")