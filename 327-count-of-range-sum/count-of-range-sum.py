class Solution:
    def countRangeSum(self, nums: list[int], lower: int, upper: int) -> int:
        prefix = [0]

        for num in nums:
            prefix.append(prefix[-1] + num)

        def mergeSort(left, right):
            if right - left <= 1:
                return 0

            mid = (left + right) // 2

            count = mergeSort(left, mid) + mergeSort(mid, right)

            j = k = mid

            for i in range(left, mid):
                while j < right and prefix[j] - prefix[i] < lower:
                    j += 1

                while k < right and prefix[k] - prefix[i] <= upper:
                    k += 1

                count += k - j

            prefix[left:right] = sorted(prefix[left:right])

            return count

        return mergeSort(0, len(prefix))