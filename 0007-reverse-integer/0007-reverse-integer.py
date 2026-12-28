
class Solution(object):
    def reverse(self, x):
        sign = 1

        if x < 0:
            sign = -1

        x = abs(x)
        num = 0

        while x > 0:
            d = x % 10

            if num > (2**31 - 1 - d) // 10:
                return 0

            num = num * 10 + d
            x = x // 10

        return num * sign

