class Solution:
    
    def numberOfSubstrings(self, s: str) -> int:
        
        last_seen = [-1,-1,-1]
        count = 0
        for i, ch in enumerate(s):
            last_seen[(ord(ch) - ord('a'))] = i
            if min(last_seen) != -1:
                count += min(last_seen) + 1
        return count


        