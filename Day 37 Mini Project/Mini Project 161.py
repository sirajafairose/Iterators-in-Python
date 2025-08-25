#Even-Odd Splitter

class EvenIterator:
    def __init__(self, numbers):
        self.numbers = numbers
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.index < len(self.numbers):
            current = self.numbers[self.index]
            self.index += 1
            if current % 2 == 0:
                return current
        raise StopIteration


class OddIterator:
    def __init__(self, numbers):
        self.numbers = numbers
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.index < len(self.numbers):
            current = self.numbers[self.index]
            self.index += 1
            if current % 2 != 0:
                return current
        raise StopIteration


nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("Even numbers:")
for num in EvenIterator(nums):
    print(num, end=' ')

print("\nOdd numbers:")
for num in OddIterator(nums):
    print(num, end=' ')
