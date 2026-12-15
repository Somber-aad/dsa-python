from typing import List


class Solution:

  def trap(self, height: List[int]) -> int:
    total_water = 0
    n = len(height)
    i = 0

    while i < n - 1:
      if height[i + 1] >= height[i]:
        i += 1
        continue

      right = i + 1
      tallest_right_idx = right

      while right < n and height[right] < height[i]:
        if height[right] >= height[tallest_right_idx]:
          tallest_right_idx = right
        right += 1

      if right == n:
        right = tallest_right_idx

      water_level = min(height[i], height[right])
      for k in range(i + 1, right):
        total_water += water_level - height[k]

      i = right

    return total_water

sol=Solution()
height = [0,2,0,3,1,0,1,3,2,1]
print(sol.trap(height))