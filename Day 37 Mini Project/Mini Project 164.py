#File Line Reader

filename = "sample.txt"

# create a file with some sample lines
with open(filename, "w") as f:
    f.write("First line\n")
    f.write("\n")  # empty line
    f.write("Second line\n")
    f.write("Third line\n")



filename = "sample.txt"

with open(filename, "r") as f:
    file_iter = iter(f)   # create an iterator from file object
    
    while True:
        try:
            line = next(file_iter)   # get next line
            line = line.strip()
            if line:                 # skip empty lines
                print(line)
        except StopIteration:
            break   # no more lines
