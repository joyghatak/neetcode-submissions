import math

class Solution:
    def reverse(self, x: int) -> int:
        MIN = -2147483648
        MAX = 2147483647

        min_div = -(MAX // 10)
        min_digit = MIN - min_div * 10

        res = 0

        while x:
            digit = int(math.fmod(x, 10))
            x = int(x / 10)

            if res > MAX // 10 or (res == MAX // 10 and digit > 7):
                return 0

            if res < min_div or (res == min_div and digit < min_digit):
                return 0

            res = res * 10 + digit

        return res