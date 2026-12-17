#SET -> Unordered collection of unique elem, means the unique elements
#are automatically removed, and unordered as in the insertion order is not #maintained at time of print() and no index based searching


# numbers = {2,3,4,5,6,7,8,9,7,7,7,71,1,1,1,34}
#CREATION: Just as we represent sets in math, Method 1
# print(numbers)
#Output: {1, 2, 3, 4, 5, 6, 7, 8, 9, 71, 34}


#CREATION: Method 2 is using the set constructor()
#We pass a list because the set() constructor only accepts a single iterable object as its argument, not multiple separate numbers
# num = set([1,2,3,4,5,6,66,66,7,7,7,81,22,17])
# print(num)


#ATTENTION!!!
# a={}
# b=set()
# print(type(a))
# print(type(b))
#Remember, an empty {} always creates a dict, so to create an empty set always use the set()

#operations on set
# numbers = {1,2,3,4,5}

#add() takes exactly one element
# numbers.add(14)

#to add multiple elements, update([4,5,6])
# numbers.update([4,5,64,11])
#.update() is designed to unpack and insert all 
# items from an iterable in one go, so just 
# unpack the N elements, and hence the time 
# complexity is 
# O(N)


#Removing the elements, can be done via two methods ->
#1. remove() but if we are removing an element that is not yet present in the set, then itraises KeyError, if we do not want this error to rise, we will use 
# 2. discard(), it remives too and if the element is not there in the set it just does nothing

#What data types can be stroed in the set?
#-> int, float, str, bool, tuple, 

#elements in the set can also be popped, but as sets do not conserve the order of the elements in the set, we must not think as to if the desired element will be popped, 

# emp=set()
# emp.pop()
# #pop() in an empty set leads to KeyError 
# strs = {"apple","mango","tree"}
# x = strs.pop()
# print(x)
# print(strs)

# A bag of unique photo names we need to prepare
# photos_to_clean = {"cat1.jpg", "dog1.jpg", "cat2.jpg"}

# # Keep going as long as there are photos left in the set
# while photos_to_clean:
#     # 1. Grab and remove one photo from the set
#     current_photo = photos_to_clean.pop()
    
#     # 2. Do your work on it (here, we just print it)
#     print("Resizing and cleaning:", current_photo)

# print("All photos are ready for ML!")

#The biggest thing to remember in set is 
#that the pop() is NOT 
#truly random

#So what is the difference in the pop() and the random.choice() is that the pop() "picks" and random value, it does not follow any probability , if we pop any value of the set, then that partiular value is picked and will be popped but random.choice() uses a random generator and hence has the chance of 1/n


#Math operations on set()
#let a = {1,2,3,4,5}, b={4,5,6,7,8}
#Union -> A | B, (a.union(b))
#Intersection -> A & B (a.intersection(b))
#Difference -> A - B, (a.difference(b)) = {1,2,3} b - a = {6,7,8}, FIND ELEMENTS IN A THAT ARE MISSING IN B
#Symmetric difference -> a.symmetric_difference(b), (a^b)={1,2,3,6,7,8} dletes the common elem and returns elem in both the set

#MEMBERSHIP Testing
# numbers = {10,20,30}
# print(20 in numbers) #True
# print(50 not in numbers) #True

#The len() on sets() returns only the number of unique elements
#Easily iterate on the set
# numbers = {10,20,30,40,50}
# for num in numbers: print(num)
#So the order of iteration is not in any particular order


# sq = {x**2 for x in range(1,11)}
# print(sq)

# num = [1,2,3,4,5,6,7,8,9]
# even = {x for x in num if x%2 ==0}
# print(even) 

#QUESTIONS IN COMPREHENSION
#Use a set comprehension to get all unique tags in lowercase.
# tags = ["Python", "ML", "python", "Data", "ml", "AI"]
# uniq = {x.lower() for x in tags}
# print(uniq)

# scores = [0.45, 0.88, 0.92, 0.45, 0.76, 0.88, 0.30]
# #Task: Extract unique scores strictly greater than 0.75.
# uniq = {x for x in scores if x > 0.75}
# print(uniq)

# emails = ["alice@gmail.com", "bob@yahoo.com", "charlie@gmail.com", "dave@outlook.com"]
# #Task: Use a set comprehension to extract all unique email domains (everything after @)
# domains = {x.split("@")[1] for x in emails}
# print(domains)
