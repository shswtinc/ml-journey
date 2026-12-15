"""
Given a dictionary of 100 model hyperparameters, 
write a loop using itertools.islice() 
to print only the first 5 key-value pairs without converting the entire dictionary into a list.
"""
#Range bound accessing in a dict is not allowed, so we need to use an iterator
from itertools import islice 

#We need a dict of 100 model hyperparams
hyperparams = {f"param_{i}":round(i*0.01,2) for i in range(1,101,1)}

"""
islice() does LAzy evaluation, hence it returns the pointer to the object, caliing print(first_five_streams) returns the memory location of the object
Alt methods include...
1. unpacking-> print(*first_five_streams)
2. typecasting-> print(dict(first_five_streams))
"""

#print only the first 5 kv pairs using only islice
first_five_streams = islice(hyperparams.items(),5)
for k,v in first_five_streams:
    print(f"key:{k} value: {v}")
    
    
#DICT lacked range based iteration, which was given to it by islice from the itertools module
#Now what if we need to give index to each kv pairs in a DICt? For that we use enumerate
#enumerate(my_dict.items()) produces on each step, a tuple wrapped around the kv pair which looks like, (0,(1,"Apple"))

"""
Using enumerate(), iterate through a dictionary and extract a new sub-dictionary containing only the items from index 2 to index 5 (inclusive)
"""

#Create a mock dict, 10 data items
data = {f"item_{i}":i*10 for i in range(10)}
#sub dictionary to store the sliced dictionary
sub_dict={}
for idx,(k,v) in enumerate(data.items()):
    if 2<=idx<=5:
        sub_dict[k] = v
    elif idx>5:break
    
print(sub_dict)