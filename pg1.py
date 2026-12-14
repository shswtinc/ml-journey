# n = int(input("Enter the number of elements: "))
# my_list = []
# for i in range(n):
#     element = int(input("Enter the element: "))
#     my_list.append(element)
# #here-> took elements from the user, and created the list

# #PRINT-> the complete list
# for i in range(n):
#     print(my_list[i])

# #PRINT-> Sum of all elements
# sum = 0
# for i in range(n):
#     sum+=my_list[i]
# print(f"the sum of the elements:{sum}")

# #PRINT-> Average of all the elements
# avg=(sum)/n
# print(f"The average is: {avg}")

# #PRINT-> Maximum of the element
# max=0
# for i in range(n):
#     if(my_list[i] > max):
#         max = my_list[i]
# print(max)

# min=10**9
# for i in range(n):
#     if(my_list[i] < min):
#         min = my_list[i]
# print(min)



#REVERSE LIST -> NO USE OF reverse() or Slicing
# list=[]
# n = int(input("How many elements?..."))
# for i in range(n):
#     val = int(input("Enter the value-> "))
#     list.append(val)
# #now reverse...
# rev_list=[]
# for i in range((n-1),-1,-1):
#     rev_list.append(list[i])
# print(rev_list)

#SECOND LARGEST ELEMENT
# arr = [10, 20, 4, 45, 99, 99]
# arr_sorted = sorted(arr)
# largest = arr_sorted[-1]
# second_max = None
# for i in range(len(arr_sorted)-2,-1,-1):
#     if(arr_sorted[i]<largest):
#         second_max = arr_sorted[i]
#         break
# print(second_max)

#ROTATE BY K POSITIONS
# arr = [1, 2, 3, 4, 5]
# n = len(arr)
# k = int(input("Enter the value of k-> "))
# print(arr[-k::+1] + arr[0:-k:+1])


#Move Zeros
# arr = [0, 1, 0, 3, 12]
# n = len(arr)
# new_arr = [0]*n
# zero_planted = 0
# for i in range(n):
#     if(arr[i]==0):
#         new_arr[n-1-i] = arr[i] #(optional)
#         zero_planted+=1
#     else:
#         new_arr[i-zero_planted] = arr[i] 
# print(new_arr)

#Find Common Elements,avoid duplicates
# a = [1, 2, 3, 4, 5]
# b = [3, 4, 5, 6, 7]
# output = []
# len_a = len(a)
# len_b = len(b)
# for i in range(len_a):
#     for j in range(len_b):
#         if(a[i] == b[j]):
#             output.append(a[i])
#             break
# print(output)

#Frequency Counter
# arr = [1, 2, 2, 3, 3, 3, 4]
# n =len(arr)
# count = 0
# for i in range(n):
#     if arr[i] in arr[:i]:
#         continue
#     count = 0
#     for j in range(n):
#         if(arr[i]==arr[j]):
#             count+=1;
#     print(f"{arr[i]} appear {count} times")


#DICTIONARY

#Student DB Dict
students = {
    "Rahul":85,
    "Aman":87,
    "Priya":78,
    "Sneha":95
}

#len() returns the length of the student dictionary
# n = len(students)
# print(n)

#PRINT THE MARKS
#to print the keys, the default when iterating in Python
#then we get the value inside that key
# for i in students:
#     print(students[i])
    
#TO PRINT NAMES
#to print the values, just print the key, as it is already the default type
# for i in students:
#     print(i)

#PRINT STUDENT WITH HIGHEST MARKS
# max = 0
# max_name = ""
# for i in students:
#     if(students[i] > max):
#         max = students[i]
#         max_name = i
# print(max_name)

# students["Aman"] = 92

# for i in students:
#     print(students[i])

#WORD FREQUENCY
# str = "python is great and python is powerful"
# words = str.split() #split() returns a 'list' of the words SSV
# wd = {}
# for word in words:
#     wd[word] = wd.get(word,0) + 1
# print(wd)

#DICT INVERSION
dict = {"a" : 1,"b":2,"c":3}
inv_dict = {}
for k,v in dict:
    inv_dict[v] = k
print(inv_dict)
#. If two keys share the same value, the later key will overwrite the earlier one