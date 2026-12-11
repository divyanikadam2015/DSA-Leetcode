class Solution:
    def lengthLongestPath(self, input: str) -> int:
        stack = [-1]
        ans = 0

        for line in input.split('\n'):
            depth = line.count('\t')
            name = line.strip('\t')

            while len(stack) > depth + 1:
                stack.pop()
            if '.' in name:
                ans = max(ans, stack[-1] + len(name) + 1)
            else:
                stack.append(stack[-1] + len(name) + 1)
        return ans                
        