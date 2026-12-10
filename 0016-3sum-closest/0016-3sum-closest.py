class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        n = len(nums)
        # Initialize with the first valid triplet sum
        closest_sum = nums[0] + nums[1] + nums[2]

        for i in range(n - 2):
            # Optional optimization: skip duplicate starting values
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, n - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]

                # Exact match is the closest possible answer
                if total == target:
                    return total

                # Update closest_sum if this triplet is closer to target
                if abs(total - target) < abs(closest_sum - target):
                    closest_sum = total

                # Move pointers toward target
                if total < target:
                    left += 1
                else:
                    right -= 1

        return closest_sum
            
