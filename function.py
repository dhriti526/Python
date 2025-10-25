# def greatestOfthree(num1, num2, num3):
#     if(num1 > num2):
#         if(num1>num3):
#             return num1
#         else:
#             return num3
#     else:
#         if(num3<num2):
#             return num2
#         else:
#             return num3
        
# print(greatestOfthree(10,8,14))


# 02 -----------------------------------------------------------------------------------------------------

# def celToFar(cel): 
#     m = ((cel * 9/5) + 32)
#     return m


# print(celToFar(0))


# 03 -------------------------------------------------------------------------------------------------------

# def sumOfNturalNumbers(n):
#     sum = 0
#     for i in range(n+1):
#         sum = i + sum
#     return sum

# print(sumOfNturalNumbers(10))

# def sumOfNturalNumbers(n):
#    if(n==1):
#     return 1
#    sum = n + sumOfNturalNumbers(n-1)
#    return sum

# print(sumOfNturalNumbers(10))


# 04 --------------------------------------------------------------------------------------------------------

def patternprint(n):
    for i in range(n):
        print("*" * (n-i))
patternprint(10)