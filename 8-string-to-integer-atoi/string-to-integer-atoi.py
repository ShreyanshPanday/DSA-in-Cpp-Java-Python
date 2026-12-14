class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MAX = 2 ** 31 - 1
        INT_MIN = -2 ** 31
        s1 = s.lstrip(' ')
        i, result, sign, n = 0, 0, 1, len(s1)
        if i < n and (s1[i] == '-' or s1[i] == '+') :
            sign = -1 if s1[i] == '-' else 1
            i += 1
        while i < n and s1[i].isdigit():
            result = (result * 10) + int(s1[i])
            if result * sign >= INT_MAX:
                return INT_MAX
            if result * sign <= INT_MIN:
                return INT_MIN
            i += 1
        return sign * result