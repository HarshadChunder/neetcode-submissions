class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = fast = prev = 0

        while True:
            prev = slow
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        walker = 0
        while walker != slow:
            walker = nums[walker]
            slow = nums[slow]

        return walker
        