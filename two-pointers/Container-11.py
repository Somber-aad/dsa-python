class Solution(object):
    def maxArea(self, height):
        left=0
        right=len(height)-1
        max_area=0

        while left<right:
            width=right-left
            
            max_height=min(height[left],height[right])
            max_area=max(max_area,max_height*width)

            if max_height==height[left]:
                left+=1
            else:
                right-=1
            
        return max_area
sol=Solution()
height=[1,7,2,5,4,7,3,6]
print(sol.maxArea(height))