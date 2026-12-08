class Solution:

    def __init__(self, nums):
        self.original = nums[:]
        

    def reset(self):
        return self.original

    def shuffle(self):
        arr = self.original[:]
        random.shuffle(arr)
        return arr
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(nums)
# param_1 = obj.reset()
# param_2 = obj.shuffle()