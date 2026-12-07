class KitchenQueue:
    def __init__(self, capacity):
        if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity <= 0:
            raise ValueError("Sức chứa phải là số nguyên dương")
        self.capacity = capacity
        self._data = [None] * capacity  
        self._head = 0   
        self._count = 0  

    def enqueue(self, code):
        if self.is_full():
            return False
        # Ô ghi đơn mới: quay về đầu vùng bằng phép chia lấy dư
        tail = (self._head + self._count) % self.capacity
        self._data[tail] = code
        self._count += 1
        return True

    def dequeue(self):
        if self._count == 0:
            return None
        code = self._data[self._head]
        self._data[self._head] = None  
        self._head = (self._head + 1) % self.capacity  
        self._count -= 1
        return code

    def peek(self):
        if self._count == 0:
            return None
        return self._data[self._head]

    def size(self):
        return self._count

    def is_full(self):
        return self._count == self.capacity

    def to_list(self):
        result = []
        for i in range(self._count):
            result.append(self._data[(self._head + i) % self.capacity])
        return result


def main():
    queue = KitchenQueue(3)
    print("Thêm 4 đơn:", [queue.enqueue(f"GF{i}") for i in range(1, 5)])

    cooked = queue.dequeue()
    print("Nấu:", cooked, "| đầu hàng:", queue.peek(), "| hàng:", queue.to_list())

    print("Thêm GF5:", queue.enqueue("GF5"), "| hàng:", queue.to_list(), "| đầy:", queue.is_full())

    print("Nấu hết:", [queue.dequeue() for _ in range(4)], "| còn:", queue.size())

    big_queue = KitchenQueue(50)
    cooked_count = 0
    for i in range(200000):
        big_queue.enqueue(f"GF{i}")
        if big_queue.size() > 40:  
            big_queue.dequeue()
            cooked_count += 1
    print("200.000 đơn, đã nấu:", cooked_count, "| đang chờ:", big_queue.size(),
          "| đầu hàng:", big_queue.peek())


if __name__ == "__main__":
    main()
