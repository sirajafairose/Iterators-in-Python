#Lazy Square Calculator

class SquareGenerator:
    def __init__(self, numbers):
        self.numbers = numbers
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if not self.numbers:   # handle empty list
            raise StopIteration
        if self.index >= len(self.numbers):
            raise StopIteration
        value = self.numbers[self.index]
        self.index += 1
        return value ** 2


# --- Accept input from user ---
try:
    n = int(input("How many numbers? "))
    if n > 0:
        nums = [int(input(f"Enter number {i+1}: ")) for i in range(n)]
    else:
        nums = []
except ValueError:
    nums = []   # fallback if user enters invalid input

# --- Use generator ---
print("Squares generated lazily:")
for sq in SquareGenerator(nums):
    print(sq)



