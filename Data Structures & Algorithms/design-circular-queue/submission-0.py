from math import inf

class MyCircularQueue:

    def __init__(self, k: int):
        self.head = 0
        self.tail = 0
        self.size = 0
        self.capacity = k
        self.q = [None] * k

    def enQueue(self, value: int) -> bool:
        # full 
        if self.capacity == self.size: 
            return False 
        else: 
        # space 
            nxt = (self.head + self.size) % self.capacity
            if self.q[nxt] == None: 
                self.q[nxt] = value
                self.size += 1
        return True 
            
    def deQueue(self) -> bool:
        if self.size == 0:
            return False
        
        if self.q[self.head] != None:
            self.q[self.head] = None 
            self.head = (self.head + 1) % self.capacity
            self.size -= 1
        return True

    def Front(self) -> int:
        if self.size == 0:
            return -1
        if self.head != None:
            return self.q[self.head]

    def Rear(self) -> int:
        if self.size == 0:
            return -1
        
        last = (self.head + self.size - 1) % self.capacity
        if self.q[last] != None:
            return self.q[last]

    def isEmpty(self) -> bool:
        if self.size == 0:
            return True 
        return False 

    def isFull(self) -> bool:
        if self.size == self.capacity: 
            return True
        return False

# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()