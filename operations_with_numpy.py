import numpy as np

arr = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
print(arr)

new_arr = arr
new_arr[new_arr % 2 != 0] = -1

print("\nArray with odd numbers replaced:")
print(new_arr)

arr = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
two_dimensional_arr = arr.reshape(2, 5)

print("\n2D array:")
print(two_dimensional_arr)

even_sum = 0
for number in arr:
    if number % 2 == 0:
        even_sum += number

print("\nSum of even numbers:")
print(even_sum)