class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen: dict[int, int] = {}

        for j, val in enumerate(nums):
            need = target - val
            if need in seen:
                return [seen[need], j]  # seen[need] < j is guaranteed
            seen[val] = j

        return []  