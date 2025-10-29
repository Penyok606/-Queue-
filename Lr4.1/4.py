class MyCircularDeque:
    def __init__(self, k: int):
        self.capacity = k
        self.deque = [0] * k
        self.size = 0
        self.front = 0  # індекс переднього елемента
        self.rear = 0   # індекс наступного за останнім елементом

    def insertFront(self, value: int) -> bool:
        if self.isFull():
            return False
        self.front = (self.front - 1 + self.capacity) % self.capacity
        self.deque[self.front] = value
        self.size += 1
        return True

    def insertLast(self, value: int) -> bool:
        if self.isFull():
            return False
        self.deque[self.rear] = value
        self.rear = (self.rear + 1) % self.capacity
        self.size += 1
        return True

    def deleteFront(self) -> bool:
        if self.isEmpty():
            return False
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return True

    def deleteLast(self) -> bool:
        if self.isEmpty():
            return False
        self.rear = (self.rear - 1 + self.capacity) % self.capacity
        self.size -= 1
        return True

    def getFront(self) -> int:
        if self.isEmpty():
            return -1
        return self.deque[self.front]

    def getRear(self) -> int:
        if self.isEmpty():
            return -1
        return self.deque[(self.rear - 1 + self.capacity) % self.capacity]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.capacity
myCircularDeque = MyCircularDeque(3)
print(myCircularDeque.insertLast(1))   # True
print(myCircularDeque.insertLast(2))   # True
print(myCircularDeque.insertFront(3))  # True
print(myCircularDeque.insertFront(4))  # False, черга повна
print(myCircularDeque.getRear())       # 2
print(myCircularDeque.isFull())        # True
print(myCircularDeque.deleteLast())    # True
print(myCircularDeque.insertFront(4))  # True
print(myCircularDeque.getFront())      # 4
