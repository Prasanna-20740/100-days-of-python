
class Solution:
    def fizzBuzz(self, n):

        result = []

        for i in range(1, n + 1):

            if i % 3 == 0 and i % 5 == 0:
                result.append("FizzBuzz")

            elif i % 3 == 0:
                result.append("Fizz")

            elif i % 5 == 0:
                result.append("Buzz")

            else:
                result.append(str(i))

        return result


# Function calling
obj = Solution()

print(obj.fizzBuzz(3))
print(obj.fizzBuzz(5))
print(obj.fizzBuzz(15))
