# LC 0704 Binary Search (Easy, Binary Search). Speed check, 2026-12-22.
# Google medium rules: nothing runs until the Prove beat declares this correct.


class Solution:
    def search(self, nums: list[int], target: int) -> int:

        left, right = 0, len(nums) - 1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] > target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                return mid

        return -1  

if __name__ == "__main__":
    # Prove beat only. Trace these by hand first.
    s = Solution()
    assert s.search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert s.search([-1, 0, 3, 5, 9, 12], 2) == -1
    assert s.search([-1, 0, 3, 5, 9, 12], -1) == 0     # first element
    assert s.search([-1, 0, 3, 5, 9, 12], 12) == 5     # last element
    assert s.search([5], 5) == 0                       # one element, found
    assert s.search([5], -5) == -1                     # one element, missing
    print("ok")


"""
[-1, 0, 3, 5, 9, 12]
target 2

pass   left   right   mid   nums[mid]   move
  1      0      5       2     3        > 2, right = 1
  2      0      1       0    -1        < 2, left = 1
  3      1      1       1     0        < 2, left = 2
  4      2      1       loop breaks     return -1      
"""


"""
0 + (5 - 0) // 2 = 2
0 + (1 - 0) // 2 = 0
1 + (1 - 1) // 2 = 1
"""