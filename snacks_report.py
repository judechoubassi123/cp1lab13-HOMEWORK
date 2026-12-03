
valid_rows = []
sold = {}
kinds = {}

try:
    with open("snacks.txt", "r") as file:

        for line in file:
            fields = line.strip().split(",")

            name = fields[0]
            snack = fields[1]

            try:
                amount = int(fields[2])
            except ValueError:
                continue

            row = (name, snack, amount)
            valid_rows.append(row)

            sold[name] = amount

            if snack not in kinds:
                kinds[snack] = []

            kinds[snack].append(name)

    print(len(valid_rows))
    print("Sold:", sold)
    print("Kinds:", kinds)
    print(len(kinds["chips"]))

    with open("big.txt", "w") as output:

        for row in valid_rows:
            name = row[0]
            amount = row[2]

            if amount >= 3:
                output.write(name + "\n")

except FileNotFoundError:
    print("File not found.")
