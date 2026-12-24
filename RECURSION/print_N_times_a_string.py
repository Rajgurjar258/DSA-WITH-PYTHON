class Solution:
    def printNtimes(self, n):
        if n == 0:
            return

        print("XYZ", end=" ")
        self.printGfg(n - 1)