num_list = [12, 32, 45, 77, 80, 92, 33, 57, 97, 98, 110, 111, 122]
new_list = [x ** 2 for x in num_list if x % 2 == 0]
print(new_list)
