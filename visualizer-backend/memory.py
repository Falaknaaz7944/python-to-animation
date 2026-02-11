class Memory:
    def __init__(self):
        self.stack = {}
        self.heap = {}
        self.stack_y = 150
        self.heap_y = 150

    def alloc_stack(self, var, value):
        self.stack[var] = {
            "value": value,
            "x": 100,
            "y": self.stack_y
        }
        self.stack_y += 70
        return self.stack[var]

    def alloc_heap(self, var, value):
        self.heap[var] = {
            "value": value,
            "x": 500,
            "y": self.heap_y
        }
        self.heap_y += 70
        return self.heap[var]

    def get(self, var):
        return self.stack.get(var) or self.heap.get(var)
