#getting to learn strings and dictionaries in python in detail
# strings
str1 = "Nagpur to Pune"
#  striping is used to remove the leading and trailing spaces from the string
str1 = str1.strip()
print(str1)
#lower is used to convert the string into lower case
str1 = str1.lower()
print(str1)

# # wap to count the number of times each letter appears in the string using dictionary
# dic = {}
# str2 = input("Enter the string: ")
# for char in str2:
#     if char in dic:
#         dic[char] += 1 # it will increment the value of the key by 1 if the key is already present in the dictionary
#     else:
#         dic[char] = 1
# print(dic)

# sqare of 1 to 10 in one comprehension
# comprehension is used to create a new list by applying an expression to each item in an existing list
squares = [x**2 for x in range(1, 11)] # it simply means you can create loops in one line and it is called list comprehension
print(squares)

dic = {"a": 3, "b": 1}
# we can print key with greatest value in the dictionary 
greatest_key = max(dic, key=dic.get)
greatest_value = dic[greatest_key]
print(f"Key with greatest value: {greatest_key}, Greatest value: {greatest_value}")