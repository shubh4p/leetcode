class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        new =[]
        result =[]
        for i in nums:
            i = str(i)
            new.append(i)
        n=len(new)
        for i in range(n):
            for j in range(n-i-1):
                if new[j] + new [j+1] < new[j+1] +new[j]:
                    new[j], new[j+1] = new[j+1] , new[j]
        if new[0]=="0":
            return "0"
        result = "".join(new)
        return result

        