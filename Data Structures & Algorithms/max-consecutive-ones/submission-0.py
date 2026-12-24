class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        counter = 0
        highest_consecutive = []
        
        for i in range(len(nums)):
            if nums[i] == 1:
                counter += 1
            else:
                highest_consecutive += [counter]
                counter = 0

        highest_consecutive += [counter]

        return max(highest_consecutive)