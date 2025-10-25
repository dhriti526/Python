# 07 ----------------------------------------------------------------------------------------------------------------------------------------

# fagg = True
# with open('sample.txt') as f:
#     i = 1
#     data = True
#     fagg = True
#     while data:
#         data = f.readline()
#         if 'python' in data.lower():
#             print("python is present in the file")
#             print(i)
#             print(data)
#             fagg = False
#         i = i+1
# if(fagg):
#     print("python is not present")
    

# 08 -----------------------------------------------------------------------------------------------------------------------------------------------

with open('sample.txt') as f:
    data = f.read()
    with open('copied.txt','w') as c:
        c.write(data)