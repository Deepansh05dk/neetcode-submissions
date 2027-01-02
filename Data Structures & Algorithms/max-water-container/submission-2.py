class Solution:
    def maxArea(self, heights: List[int]) -> int:
        start, end = 0, len(heights) - 1
        max_h = max(heights)
        ans = 0

        while start < end:
            width = end - start
            if ans >= max_h * width:
                break

            val1, val2 = heights[start], heights[end]
            if val1 < val2:
                area = val1 * width
                start += 1
            else:
                area = val2 * width
                end -= 1

            if area > ans:
                ans = area

        return ans

