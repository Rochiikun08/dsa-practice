class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        
        counts = {0: 1}
        running = 0
        answer = 0

        for num in nums:
            running += num
            answer += counts.get(running - k, 0)
            counts[running] = counts.get(running, 0) + 1
        return answer