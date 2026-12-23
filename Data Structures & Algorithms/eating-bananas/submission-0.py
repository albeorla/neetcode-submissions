# LC 0875 Koko Eating Bananas (Medium, Binary Search). First pass, 2026-12-23.
# Google medium rules: nothing runs until the Prove beat declares this correct.
#
# Koko loves to eat bananas. There are n piles of bananas, and the i-th pile has
# piles[i] bananas. The guards have gone and will come back in h hours.
#
# Koko can decide her bananas-per-hour eating speed, k. Each hour, she chooses
# some pile and eats k bananas from it. If the pile has fewer than k bananas, she
# eats all of them and eats nothing more during that hour.
#
# Koko likes to eat slowly, but she still wants to finish all the bananas before
# the guards return. Return the minimum integer k such that she can eat all the
# bananas within h hours.
#
# Example 1: piles = [3,6,7,11], h = 8 -> 4
# Example 2: piles = [30,11,23,4,20], h = 5 -> 30
# Example 3: piles = [30,11,23,4,20], h = 6 -> 23
#
# Constraints:
#   1 <= piles.length <= 10^4
#   piles.length <= h <= 10^9
#   1 <= piles[i] <= 10^9

"""
FRAME
Restate:

Example by hand:

Constraints that matter:

Clarifying question:
"""
import math

class Solution:

    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left = 1
        right = max(piles)
        answer = right

        while left <= right:
            mid = left + (right - left) // 2
            hours = sum(math.ceil(p / mid) for p in piles)
            if hours <= h: 
                right = mid - 1
                answer = min(answer, mid)
            else:
                left = mid + 1

        return answer


if __name__ == "__main__":
    # Prove beat only. Trace these by hand first.
    s = Solution()
    assert s.minEatingSpeed([3, 6, 7, 11], 8) == 4
    assert s.minEatingSpeed([30, 11, 23, 4, 20], 5) == 30
    assert s.minEatingSpeed([30, 11, 23, 4, 20], 6) == 23
    assert s.minEatingSpeed([5], 10) == 1                  # lots of time: slowest speed
    assert s.minEatingSpeed([1, 1, 1, 1], 4) == 1          # one hour per pile
    assert s.minEatingSpeed([10**9], 2) == 500_000_000     # one huge pile
    print("ok")


"""
example

piles = [3, 6, 7, 11], h = 8, answer 4


Step 2 Algorithm Walk

low = 1 + high = 11 = 12 // 2 = mid = 6 => piles[6] = yes so you disclude 6-11
low = 1 + high = 5  = 6  // 2 = mid = 3 => piles[3] = no so you disclude 1-3
low = 4 + high = 5  = 9  // 2 = mid = 4 -> piles[4] = yes so you now now 4 is the smallest yes though i'm unclear how you don't know there is a smaller yes

"""