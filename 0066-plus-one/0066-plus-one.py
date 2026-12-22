class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        num = ""
        for i in digits:
            num += str(i)
        key =  int(num)+1
        result = []
        for i in str(key):
            result.append(int(i))
        return result


            

        