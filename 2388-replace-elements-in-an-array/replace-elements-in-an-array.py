class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mpp = {}
        
        for i in range(len(nums)):
            mpp[nums[i]] = i

        for oldVal, newVal in operations:
            idx = mpp[oldVal]

            del mpp[oldVal]
            mpp[newVal] = idx

            nums[idx] = newVal

        return nums    
