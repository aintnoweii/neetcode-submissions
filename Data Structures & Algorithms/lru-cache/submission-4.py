class LRUCache:
    class Node:
        def __init__(self, value: int, key: int, prev=None, next=None):
            self.val = value
            self.next = next
            self.prev = prev
            self.key = key

    def __init__(self, capacity: int):
        self.map = {}
        self.start = None
        self.end = None
        self.capacity = capacity
        self.size = 0

    def get(self, key: int) -> int:
        if key in self.map:
            val = self.map[key].val
            self.reinsert(key)
            return val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            self.map[key].val = value
            self.reinsert(key)
        else:
            if self.size == self.capacity:
                del self.map[self.start.key]
                self.start = self.start.next
                if self.start:
                    self.start.prev = None
                else:
                    self.end = None
                self.size -= 1
            
            node = self.Node(value, key, self.end, None)
            
            if self.size == 0:
                self.start = node
                self.end = node
            else:
                self.end.next = node
                self.end = self.end.next
            
            self.size += 1

            self.map[key] = node

    def reinsert(self, key: int):
        node = self.map[key]
        if node is self.end:
            return
        if node is self.start:
            self.start = self.start.next

        nextTemp = node.next
        prevTemp = node.prev
        if prevTemp:
            prevTemp.next = nextTemp
        if nextTemp:
            nextTemp.prev = prevTemp

        node.prev = self.end
        self.end.next = node
        node.next = None

        self.end = self.end.next