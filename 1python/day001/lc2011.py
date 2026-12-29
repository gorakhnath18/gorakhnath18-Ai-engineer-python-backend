class Solution(object):
    def finalValueAfterOperations(self, operations):
        x = 0
        for op in operations:
            if op[1] == '+':
                x += 1
            else:
                x -= 1
        return x


if __name__ == "__main__":
    solver = Solution()
    tests = [
        ["--X", "X++", "X++"],
        ["++X", "++X", "X++"],
        ["X++", "++X", "--X", "X--"],
    ]
    for ops in tests:
        print(ops, "->", solver.finalValueAfterOperations(ops))