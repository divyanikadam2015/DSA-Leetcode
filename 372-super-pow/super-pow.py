class Solution:
    def superPow(self, a: int, b: list[int]) -> int:
        MOD = 1337

        def myPow(a, k):
            result = 1
            a %= MOD

            while k > 0:
                if k % 2 == 1:
                    result = (result * a) % MOD

                a = (a * a) % MOD 
                k //= 2
            return result
        result = 1

        for digit in b:
            result = (myPow(result, 10) * myPow(a, digit)) % MOD
        return result               
        