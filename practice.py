# a = 234
# b = str(a)
# print(b)
# # print(type(reversed(b)))



# class Solution(object):
#     def reverse(self, x):
#         """
#         :type x: int
#         :rtype: int
#         """
#         # a = str(x)
#         # return int(reversed(a))
#         y= str(x)
#         rversed = ""

#         for char in y:
#             rversed = char+ rversed

#         print(int(rversed))
#     reverse(0, -345)


# foo={"Name":"Maddy","Age":18}
# print(foo.get("Name"))
# foo_bar={"Address":"India"}
# foo.update(foo_bar)

# crew_details={
#     "Pilot":"Kumar",
#     "Co-pilot":"Raghav",
#     "Head-Strewardess":"Malini",
#     "Stewardess":"Mala"
# }
# print(type(crew_details))
# print(crew_details)
# print("Co-pilot:",crew_details.get("Co-pilot"))
# crew_details.update({"Flight Attendant":"Jane", "Co-pilot":"Henry"})
# print(crew_details)
# print("Co-pilot:",crew_details.get("Co-pilot"))
# print("Flight Attendant:",crew_details["Flight Attendant"])

# Items = {"Carrot", "Chilly", "Pepper"}
# print(Items)

# Items.pop()
# print(Items)

# Items = {"Carrot", "Chilly", "Pepper"}
# print(type(Items))
# Items.clear()
# print(Items)



# import math
# num_list=[100.5,30.465,-1.22,20.15]
# print(type(num_list))
# num_list.insert(1, -100.9)
# print(num_list)
# num_list.pop(0)
# print(num_list)
# num_list.sort()
# print(num_list)
# print(math.fabs(num_list[0]))
# print(math.ceil(math.fabs(num_list[0])))

# ----------------------------course doubt
# import re
# word="New Airlines4"
# if(re.search(r"^N",word) and re.search(r"e$",word)):
#     print(re.sub(r"New",r"Old",word))
# else:
#     print(re.sub(r"s(\d{1})",r"S",word))
 
# New AirlineS4
        
# from collections import Counter


# class Solution(object):
#     def equalFrequency(self, word):
	
#         counter = Counter(word)
#         print(counter)
#         for c in word:
#             counter[c] -= 1
            
#             if counter[c] == 0:
#                 counter.pop(c)
#             print(len(set(counter.values())))
#             if len(set(counter.values())) == 1:
#                 return True

#             counter[c] += 1
#         return False
    
#     print(equalFrequency(0,"aabb"))



# nums = [1,2,10,1]
# count = 0
# for i in range(1,len(nums)+1):
#     if nums[i]<=nums[i-1]:
#         count = count+1
#         if count>1:
#             print(False)
#         # nums.pop(i)
# print(count)
# if count == 0:
#     print(False)
# else:
#     print(True)

from math import gcd


a = 3
b= 10

print(gcd(a,b))