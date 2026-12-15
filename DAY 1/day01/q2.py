#Q2:
    #Count Even and Odd Numbers
#Take a list of numbers as input (comma-separated).
#Count how many are even and how many are odd.
#Print results.
#Example Input:10, 21, 4, 7, 8
def count_even_odd(numbers):
    even = 0
    odd = 0

    for n in numbers:
        num = int(n)
        if num % 2 == 0:
            even = even + 1
        else:
            odd = odd + 1

    print("Even numbers:", even)
    print("Odd numbers:", odd)


data = input("Enter numbers separated by comma: ")
num_list = data.split(",")
count_even_odd(num_list)