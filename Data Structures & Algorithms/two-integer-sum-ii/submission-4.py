class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        hashs = {}

        for i, num in enumerate(numbers):
            complement = target - num

            if complement in hashs:
                return [hashs[complement] , i+1 ]
            else:
                hashs[num] = i+1    
        