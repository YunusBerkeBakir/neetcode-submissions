class Solution:
    def findMin(self, nums: List[int]) -> int:
        nums.sort()
        lenght = int(len(nums)/2)
        while lenght != 0: #3
            if nums[lenght-1] < nums[lenght]: #3 - 4
                lenght = int(lenght/2)
            else:
                lenght = int(lenght + (lenght/2))
        return nums[lenght]






        