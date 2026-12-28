# this file contains a revision of python syntax and basic programming concepts. 
# variable 
name = "prabhav"
age = 19
city = "nagpur"

a = f"hi my name is {name} and im {age} yo and live in {city}"
print(a)

# lists and loops
# lists are mutable and can contain different data types
b = f"my anchors are :"
print(b)
anchors = ["body", "content", "AI"]
# tuples are immutable and can contain different data types
anchors_tuple = ("body", "content", "AI")
# sets are mutable and can contain different data types but cannot contain duplicates
anchors_set = {"body", "content", "AI"}
# dictionaries are mutable and can contain different data types but cannot contain duplicates
anchors_dict = {"body": "doing gym and make diet food",
                 "AI": "learning AI and ML",
                 "content": "making content for earning travelling",
                 "Followers": 2824}

# for loop is used to iterate over a sequence (list, tuple, dictionary, set, or string)
for i in anchors_dict:
    print(f"{i}: {anchors_dict[i]}")
# while loop is used to execute a block of code as long as a condition is true

# functions
# functions are used to group a set of statements together to perform a specific task
def score(done, total):
    percentage = (done / total) * 100
    print(f"you have done {percentage:.2f}% of the {done}/{total} daily tasks") # .2f is used to format the float to 2 decimal places
    return percentage
score = score(1, 5)

# if else statements are used to execute a block of code if a condition is true and another block of code if the condition is false
if score > 50.00:
    print("you have won the day")
else:
    print("tommorows target is 50% of the daily tasks")
    