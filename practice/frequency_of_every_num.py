numbers = [10, 20, 10, 30, 20, 10, 40]

checked = []

for num in numbers:

    if num not in checked:
        count = 0

        for x in numbers:
            if x==num:
                count += 1

        print(f"{num} appears {count} times")
        checked.append(num)