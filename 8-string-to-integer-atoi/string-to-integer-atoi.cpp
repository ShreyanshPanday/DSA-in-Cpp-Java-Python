class Solution {
public:
    int myAtoi(string s) {
        int n = s.size(), i = 0, sign = 1;
        long long result = 0;
        while(i < n && s[i] == ' ') i++;
        if(s[i] == '+') {
            sign = 1;
            i++;
        }
        else if(s[i] == '-'){
            sign = -1;
            i++;
        } 
        while(i < n && s[i] >= '0' && s[i] <= '9'){
            result = (result * 10) + (s[i] - '0');
            i++;
            long long ans = sign * result;
            if(ans >= INT_MAX) return INT_MAX;
            else if(ans <= INT_MIN) return INT_MIN;
        }
        return sign * (int)result;
    }
};