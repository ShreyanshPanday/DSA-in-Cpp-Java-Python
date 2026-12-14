class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MAX = 2 ** 31 - 1
        INT_MIN = -2 ** 31
        i, result, sign, n = 0, 0, 1, len(s)
        while i < n and s[i] == ' ':
            i += 1
        if i < n and (s[i] == '-' or s[i] == '+') :
            sign = -1 if s[i] == '-' else 1
            i += 1
        while i < n and s[i].isdigit():
            result = (result * 10) + int(s[i])
            if result * sign >= INT_MAX:
                return INT_MAX
            if result * sign <= INT_MIN:
                return INT_MIN
            i += 1
        return sign * result