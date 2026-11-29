class Solution:
    def wiggleSort(self, nums: list[int]) -> None:
        nums.sort()
        n = len(nums)

        arr = nums[:]
        mid = (n + 1) // 2

        j = mid - 1
        k = n - 1

        for i in range(n):
            if i % 2 == 0:
                nums[i] = arr[j]
                j -= 1
            else:
                nums[i] = arr[k]
                k -= 1    
        """
        Do not return anything, modify nums in-place instead.
        """
        