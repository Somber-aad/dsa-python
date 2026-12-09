#One solution that comes to mind is to sort the array and compare it 
#However, i want to try using hashtable to try solve this by counting the number of characters in 
#in both strings 

class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        s_dict={}
        t_dict={}
        for char in s:
            if char in s_dict:
                s_dict[char]+=1
            else:
                s_dict[char]=1
        for char in t:
            if char in t_dict:
                t_dict[char]+=1
            else:
                t_dict[char]=1
        return s_dict == t_dict

sol=Solution()
s="anagram"
t="gramana"
print(f"Is it anagram: {'Yes' if sol.isAnagram(s, t) else 'NO'}")