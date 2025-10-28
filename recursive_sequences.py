def make_closed(initial: float, coefficient: float, offset: float):
    return lambda n: (initial + offset) * coefficient ** (n - 1) - offset

def evaluate(sequence: float, n: int):
    if not n > 0: return
    print(sequence(n))

def evaluate_range(sequence: float, n: int, r: int):
    if not r > 0: return
    for i in range(n, n + r): 
        evaluate(sequence, n=i)

def redef_sequence() -> float:
    print("create a recursive sequence of the form\na(n) = m(a(n - 1)) + b.\n")
    i = input("initial, a(1): ")
    c = input("linear coefficient, m: ")
    o = input("offset, b: ")
    return make_closed(float(i), float(c), float(o))

def main():
    print()
    sequence = redef_sequence()

    print("\ncommand syntax:")
    print("sequence -- define the sequence")
    print("eval [n] -- evaluate at 'n'")
    print("eval [n] [r] -- evaluate 'r' terms beginning at 'n'")
    print("exit -- exit")

    user_in = [""]
    while user_in[0] != "exit":
        user_in = input("\n").split()
        if user_in[0] == "sequence": 
            sequence = redef_sequence()
        elif user_in[0] == "eval" and len(user_in) == 2:
            evaluate(sequence, int(user_in[1]))
        elif user_in[0] == "eval" and len(user_in) == 3:
            evaluate_range(sequence, int(user_in[1]), int(user_in[2]))
        elif user_in[0] == "exit":
            break
        else: 
            print("invalid command")

if __name__ == "__main__":
    main()