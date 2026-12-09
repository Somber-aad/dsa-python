#Approach: keep a main dictionary with sorted keys with values as a list to group words that have the same key and
# store them into the same list 
class Solution:
    def groupAnagrams(self,strs):
        

        main_dict = {}

        for word in strs:
            sorted_letters = sorted(word)
            key = "".join(sorted_letters)
    
            if key not in main_dict:
                main_dict[key] = []
        
            main_dict[key].append(word)

        return list(main_dict.values())

strs = ["act","pots","tops","cat","stop","hat"]
sol=Solution()
print(sol.groupAnagrams(strs))

