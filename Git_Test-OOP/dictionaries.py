#Dicitonaries are key value pairs: 
#Additionally, the values within them are changable, ordered but no DUPLICATES


#Constructing a Dictionary
roomates = {
    "Joel":"Jijo",
    "Alex": "Al-Murrani",
    "Noah": "Hawkinson-Penny"
}



#Basic Methods
roomates.get("Joel")
#This Method stores the value in this object/instance
roomates.update({"Ishan":"Patil"})
#This method basically adds an new key and value
roomates.pop("Noah")
#This item will remove that key and value
roomates.popitem()
#No need for pasisng in values, because this will automatically remove the most recent addition
roomates.keys()
#thsi will only get the keys in a dict.
roomates.values()
#This will return a list of all the values within the dict
roomates.items()
#This will return a tuple within a list of all the values and pairs.
'''
for key, value in roomates.items():
    print(f"{key}:{value})

Idk this is the way to access each one separately within a for loop, idk how it works but it works
'''