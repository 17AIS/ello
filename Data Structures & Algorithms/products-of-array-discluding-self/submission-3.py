class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        mul = 1
        zero = False

        for i in nums:
            if zero and i == 0:
                return [0] * len(nums)
            if i == 0:
                zero = True
                continue
            mul *= i
        print(mul) 

        output = []
        for i in nums:
            if i == 0:
                output.append(mul)
            elif zero:
                output.append(0)
            else:
                output.append(int(mul/i))
        
        return output