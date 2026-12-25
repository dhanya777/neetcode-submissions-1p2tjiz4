class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        num_str=""

        for i in range(len(digits)):
            num_str=num_str+str(digits[i])
        new_str=int(num_str)+1
        new_str=str(new_str)

        res=[]
        for i in new_str:
            res.append(i)
        return res
        