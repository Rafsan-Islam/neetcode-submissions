class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        l, r = 0, len(heights) - 1
        product = 0

        while l < r:
            area = (r - l) * min(heights[l], heights[r])
            product = max(area, product)
            
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return product
            
                