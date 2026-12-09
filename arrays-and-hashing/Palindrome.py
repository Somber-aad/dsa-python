class Solution(object):
    def isPalindrome(self, s):
        newstr = "".join(char.lower() for char in s if char.isalpha())
        #We check if every char in str is alphabet or not which will elimate any special symbols spaces etc
        p1 , p2=0,len(newstr)-1
        
        if len(s)<1:
            return "Palindrome"
        for _ in range(0,len(newstr)//2):
            if newstr[p1]==newstr[p2]:
                p1+=1;p2-=1
            else:
                return "Not Palindrome"
        return "Palindrome"


sol=Solution()
str="Was it a car or a cat I saw?"
print(sol.isPalindrome(str))
# wasitacaroracatisaw