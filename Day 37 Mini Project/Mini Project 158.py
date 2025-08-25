#Custom Range Generator

class MyRange:
    def __init__(self, start, end):
        self.start = start
        self.end = end

    def __iter__(self):
        return MyRangeIterator(self.start, self.end)


class MyRangeIterator:
    def __init__(self, start, end):
        self.current = start
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.end:
            raise StopIteration
        value = self.current
        self.current += 1
        return value
    
r = MyRange(3, 7)

print("First loop:")
for i in r:
    print(i)

print("Second loop:")
for i in r:  # Should start from 3 again
    print(i)

