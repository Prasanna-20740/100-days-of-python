nums = [1, 2, 3, 1]

class Solution:
    def containsDuplicate(self, nums):
        s = set()

        for i in nums:
            if i in s:
                return True
            else:
                s.add(i)

        return False


obj = Solution()
result = obj.containsDuplicate(nums)

print("Result:", result)
