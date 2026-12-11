sample = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

def solve(program):
    data = "roygbv" * len(program)  # Repeat the pattern to ensure it's long enough
    moved = 0
    for char in program:
        moved += 1
        while data[moved] != char:
            moved += 1
    return moved

def reorder(program):
    reordered_program = ""
    reordered_program += "r" * program.count("r")
    reordered_program += "v" * program.count("v")
    reordered_program += "b" * program.count("b")
    reordered_program += "g" * program.count("g")
    reordered_program += "y" * program.count("y")
    reordered_program += "o" * program.count("o")
    return reordered_program

if __name__ == "__main__":
    program = open("src/day2/full_data").readlines()[0]
    print(solve(program))
    print(solve(reorder(program)))