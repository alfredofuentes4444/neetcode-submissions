class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        resized_array = [0] * (len(nums) * 2)

        for i in range(len(nums)):
            resized_array[i] = nums[i]
            resized_array[i + len(nums)] = nums[i]
        
        return resized_array