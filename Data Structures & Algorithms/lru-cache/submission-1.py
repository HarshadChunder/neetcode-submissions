class Node:
    def __init__(self, key = 0, val = 0, next = None, prev = None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.head = Node()
        self.tail = Node()

        self.head.next = self.tail
        self.tail.prev = self.head

        self.cache = {}
        self.capacity = capacity 
        

    def get(self, key: int) -> int:
        retrieved = self.cache.get(key)

        if retrieved == None:
            return -1
        else:
            retrieved.prev.next = retrieved.next
            retrieved.next.prev = retrieved.prev

            retrieved.prev = self.tail.prev
            retrieved.next = self.tail

            self.tail.prev.next = retrieved
            self.tail.prev = retrieved

            return retrieved.val

    def put(self, key: int, value: int) -> None:
        retrieved = self.cache.get(key)

        if retrieved == None:
            self.cache[key] = Node(key, value, self.tail, self.tail.prev)
            self.tail.prev.next = self.cache[key]
            self.tail.prev = self.cache[key]

            if len(self.cache) > self.capacity:
                LRU = self.head.next
                self.head.next = LRU.next
                LRU.next.prev = self.head
                self.cache.pop(LRU.key, None)
        else:
            retrieved.prev.next = retrieved.next
            retrieved.next.prev = retrieved.prev

            self.cache[key] = Node(key, value, self.tail, self.tail.prev)
            self.tail.prev.next = self.cache[key]
            self.tail.prev = self.cache[key]
        
