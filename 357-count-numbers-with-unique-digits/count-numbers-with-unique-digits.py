class Solution:
    def countNumbersWithUniqueDigits(self, n: int) -> int:

        if n == 0:
            return 1
        result = 10
        unique = 9
        available = 9

        for i in range(2, n + 1):
            unique *= available
            result += unique
            available -= 1

            if available == 0:
                break
        return result           
        