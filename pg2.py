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



"""
Since Python 3.7+ preserves insertion order, write a one-liner using reversed() to iterate over the last 3 inserted items of a dictionary
"""
data = {"a": 1, "b": 2, "c": 3, "d": 4, "e": 5, "f": 6}
for k,v in islice(reversed(data.items()),3): print(f"{k}:{v}")


"""
When Python reaches for k, v in islice(reversed(data.items()), 3):, it evaluates the expression after in one single time before the loop even begins, 
so that is the reason how it prints f e d, coz
1. reverses the whole dict
2. checks for the 3 iterations done
3. And Iterators have memory too
"""


"""
Given a dictionary of {epoch: validation_loss}, iterate through the dictionary and stop immediately (using break) once the validation loss drops below 0.05, collecting only the epochs processed up to that point.
"""
#In ML, we need to stop instantly as we hit a condition(threshold) so we need condition 
#based breakout from the loop when working with dictionary in Python
 
"""
an epoch is one complete pass of the entire training dataset through the learning algorithm
"""

# Sample dictionary of {epoch: validation_loss}
val_losses = {
    1: 0.386,
    2: 0.686,
    3: 0.687,
    4: 0.70,
    5: 0.51,  # Drops below 0.05 here -> loop will stop after collecting epoch 5
    6: 0.03,
    7: 0.02
}
#collecting in a list, coz it said
processed_epochs = []
#in the dict, val_losses, k,v = epoch,loss, so
for epoch,loss in val_losses.items():
    processed_epochs.append(epoch)
    #ATQ, we needed to store the epochs upto where the condition failed, so we check later #and append first
    if(loss<0.05):break
print(processed_epochs)