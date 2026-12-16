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


