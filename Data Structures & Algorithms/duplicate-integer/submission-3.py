class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s1 = set()

        for ele in nums:
            if ele not in s1:
                s1.add(ele)
            
            else:
                return True
        return False