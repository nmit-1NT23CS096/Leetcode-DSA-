class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        n = len(cardPoints)
        if k > n or k < 0:
            return -1
        if k == 0:
            return 0
        if k == n:
            return sum(cardPoints)

        curr_sum = sum(cardPoints[:k])
        max_sum = curr_sum
        right = n - 1

        for left in range(k - 1, -1, -1):
            curr_sum += cardPoints[right] - cardPoints[left]
            right -= 1
            if curr_sum > max_sum:
                max_sum = curr_sum

        return max_sum