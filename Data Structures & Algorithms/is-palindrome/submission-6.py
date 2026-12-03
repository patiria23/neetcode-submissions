class Solution:
    def isPalindrome(self, s: str) -> bool:
        # set everything to lowercase
        # go through each letter, skipping over non alphanumerica chars
        # compare while l < r

        l = 0
        r = len(s) - 1
        new = s.lower()

        while l < r:
            while not new[l].isalnum() and l < r:
                l += 1
            while not new[r].isalnum() and l < r:
                r -= 1
            
            if new[l] != new[r]:
                return False
            
            l += 1
            r -= 1
        
        return True


        