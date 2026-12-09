class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = "aeiou"
        cur_vowels = 0
        max_vowels = 0

        for i in range(k):
            if s[i] in vowels:
                cur_vowels += 1
        max_vowels = cur_vowels
        for i in range(k, len(s)):
            if s[i] in vowels:
                cur_vowels += 1
            if s[i-k] in vowels:
                cur_vowels -= 1
            max_vowels = max(max_vowels, cur_vowels)
        return max_vowels
        

