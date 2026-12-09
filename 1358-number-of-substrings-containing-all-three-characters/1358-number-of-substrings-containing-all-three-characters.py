class Solution:
    
    def numberOfSubstrings(self, s: str) -> int:
        n = len(s)
        if n < 3:
            return 0
        
        left = 0
        count = 0
        freq = [0]*3
        for right in range(n):
            idx = ord(s[right]) - ord("a")
            freq[idx] += 1
            while freq[0]>0 and freq[1]>0 and freq[2]>0:
                count = count + n - right
                left_idx = ord(s[left]) - ord("a")
                freq[left_idx] -= 1
                left += 1
        return count


        


        