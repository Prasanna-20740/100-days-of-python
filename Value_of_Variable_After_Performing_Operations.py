class Solution(object):
    def finalValueAfterOperations(self, operations):
        x = 0

        for o in operations:
            if '+' in o:
                x += 1
            else:
                x -= 1

        return x


# Test the function
operations = ["--X", "X++", "X++"]

obj = Solution()
result = obj.finalValueAfterOperations(operations)

print("Final Value:", result)
