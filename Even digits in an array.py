def even_digits(arr):
    count = 0
    for n in arr:
        if n%2==0:
            print(n)
            count += 1
        else:
            continue
    return f"Count is {count}"
arr = [1,2,3,4,5,6,7,8,9,10,11,12,13,14]
print(even_digits(arr))

