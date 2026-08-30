class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        conhecidos = {}
        for i in range(len(nums)):
            faltante = target - nums[i]
            if faltante in conhecidos:
                return [conhecidos[faltante], i]
            conhecidos[nums[i]] = i
