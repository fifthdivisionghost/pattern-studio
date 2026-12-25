import patterns

MENU = {
    "1": ("Triangle", patterns.triangle),
    "2": ("Inverted triangle", patterns.inverted_triangle),
    "3": ("Pyramid", patterns.pyramid),
    "4": ("Diamond", patterns.diamond),
    "5": ("Floyd's triangle", patterns.floyd),
    "6": ("Pascal's triangle", patterns.pascal),
    "7": ("Hollow rectangle", patterns.hollow_rectangle),
}


def read_size(prompt):
    while True:
        try:
            n = int(input(prompt))
        except ValueError:
            print("Enter a whole number.")
            continue
        if 1 <= n <= 30:
            return n
        print("Choose a size from 1 to 30.")


def main():
    while True:
        print()
        for key, (name, _) in MENU.items():
            print(f"{key}) {name}")
        choice = input("Pick a pattern (q to quit): ").strip()
        if choice == "q":
            break
        if choice not in MENU:
            print("Unknown choice.")
            continue
        if choice == "7":
            lines = patterns.hollow_rectangle(read_size("Rows: "), read_size("Columns: "))
        else:
            lines = MENU[choice][1](read_size("Size: "))
        print(*lines, sep="\n")


if __name__ == "__main__":
    main()
