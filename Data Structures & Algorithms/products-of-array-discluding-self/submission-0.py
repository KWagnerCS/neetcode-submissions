class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # could just store product of all nums
        # then for each output[i], just divide by the num

        product = 1
        product_nozero = 1
        zero_count = 0
        for num in nums:
            product *= num
            if num != 0:
                product_nozero *= num
            else:
                zero_count += 1


        
        output = []
        for num in nums:
            if num != 0:
                output.append(int(product / num))
            else:
                if zero_count == 1:
                    output.append(product_nozero)
                else:
                    output.append(0)

        return output
