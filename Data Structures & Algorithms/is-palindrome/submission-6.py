class Solution:
    def isPalindrome(self, s: str) -> bool:
        ns = ""

        for char in s:
            if char.isalnum():
                ns+=char
        
        ns = ns.lower()
        return ns == ns[::-1]
