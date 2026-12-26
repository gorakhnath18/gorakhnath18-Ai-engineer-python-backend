"""class Solution(object):
    def sum(self, num1, num2):
        
        2235. Add Two Integers
        Given two integers num1 and num2, return the sum of the two integers.

        Example 1:
            Input: num1 = 12, num2 = 5 -> Output: 17 (12 + 5 = 17)
        Example 2:
            Input: num1 = -10, num2 = 4 -> Output: -6 (-10 + 4 = -6)

        Constraints:
            -100 <= num1, num2 <= 100

        :type num1: int
        :type num2: int
        :rtype: int
        ""
        # Add the two integers and store the result
        total = num1 + num2

        # Return the computed sum
        return total"""

class Solution(object):
    def sum(self, num1, num2):
        return num1 + num2


solution = Solution()
print(solution.sum(12, 5))  # 17    

