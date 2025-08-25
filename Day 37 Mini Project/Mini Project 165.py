#Fibonacci Sequence Generator

class Fibonacci:
    def __init__(self, n):
        self.n = n        # total numbers to generate
        self.count = 0    # track how many generated
        self.a, self.b = 0, 1  # first two Fibonacci numbers

    def __iter__(self):
        return self

    def __next__(self):
        if self.count >= self.n:
            raise StopIteration
        if self.count == 0:
            self.count += 1
            return 0
        elif self.count == 1:
            self.count += 1
            return 1
        else:
            self.a, self.b = self.b, self.a + self.b
            self.count += 1
            return self.b


# --- Using for loop ---
print("Fibonacci using for loop:")
for num in Fibonacci(10):
    print(num, end=" ")

print("\n")

# --- Using manual next() ---
print("Fibonacci using manual next():")
fib = Fibonacci(10)
while True:
    try:
        print(next(fib), end=" ")
    except StopIteration:
        break
