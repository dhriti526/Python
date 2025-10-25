class Solution:
    def printTriangle(self, N):
        # Code here
        print("*" * N)
        if N>2:
            for i in range(N-2):
                print("*", end = "")
                print(" " * (N-2), end = "")
                print("*")
        print("*" * N)
            
    print(printTriangle(0,2))