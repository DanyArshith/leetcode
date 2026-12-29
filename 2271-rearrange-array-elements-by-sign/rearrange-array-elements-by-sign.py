class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        pos = []
        neg = []
        for num in nums:
            if num > 0 :
                pos.append(num)
            else:
                neg.append(num)
        i,j = 0,0
        res = []
        while i < len(pos) and j < len(neg):
            res.append(pos[i])
            i += 1
            res.append(neg[j])
            j += 1
        while i < len(pos):
            res.append(pos[i])
            i += 1
        while j < len(neg):
            res.append(neg[j])
            j += 1
        return res          