#Reverse String Iterator

class ReverseStringIterator:
    def __init__(self, input_string):
        if not input_string:
            raise ValueError("Input string cannot be empty.")
        self.string = input_string
        self.index = len(input_string) - 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < 0:
            raise StopIteration
        char = self.string[self.index]
        self.index -= 1
        return char


try:
    text = input("Enter a string: ")
    rev_iter = ReverseStringIterator(text)
    
    print("Reversed characters:")
    for char in rev_iter:
        print(char)
except ValueError as e:
    print("Error:", e)
