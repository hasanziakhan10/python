def analyze_numbers(numbers):
    largest=numbers[0]
    smallest=numbers[0]
    even_count=0
    odd_count=0

    for num in numbers:
        if num>largest:
            largest=num
        if num<smallest:
            smallest=num
        if num%2==0:
            even_count+=1
        else:
            odd_count+=1
       
    return largest,smallest,even_count,odd_count


numbers = [12, 7, 45, 8, 23, 10, 56]

big,small,even,odds = analyze_numbers(numbers)

print(f"Largest: {big}")
print(f"Smallest:{small}")
print(f"Even numbers are: {even}")
print(f"Odd numbers are: {odds}")