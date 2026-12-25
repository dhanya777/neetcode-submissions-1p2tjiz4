class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n=len(digits)
        carry=1
        res=[0]*n
        i=n-1

        while i>=0:
            temp_sum=digits[i]+carry
            res[i]=temp_sum%10
            carry=temp_sum//10
            i-=1
        
        if carry==1:
            new_res=[0]*(n+1)
            new_res[0]=1
            for i in range(n):
                new_res[i+1]=res[i]
            return new_res
        return res

        # num_str = "".join(map(str,digits))

        # # # for i in range(len(digits)):
        # # #     num_str=num_str+str(digits[i])
        
        # # new_str=int(num_str)+1
        # # new_str=str(new_str)

        # res=[]
        # for i in str(int(num_str)+1):
        #     res.append(i)
        # return res
        