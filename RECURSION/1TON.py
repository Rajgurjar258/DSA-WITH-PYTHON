class Solution:
    def printTillN(self, n):
        if n > 0:
            self.printTillN(n - 1)
            print(n)

x=Solution()
x.printTillN(15)