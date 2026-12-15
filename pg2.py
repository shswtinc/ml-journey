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
