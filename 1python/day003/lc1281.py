class Solution:
    def subtractProductAndSum(self, n):
        product = 1
        digit_sum = 0

        while n > 0:
            digit = n % 10
            product *= digit
            digit_sum += digit
            n //= 10

        return product - digit_sum


if __name__ == "__main__":
    solution = Solution()
    print(solution.subtractProductAndSum(234))
    print(solution.subtractProductAndSum(4421))
