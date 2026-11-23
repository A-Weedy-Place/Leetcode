class Solution(object):
    def lastStoneWeight(self, stones):
        """
        :type stones: List[int]
        :rtype: int
        """
        while len(stones) > 1:
            stones.sort()
            if stones[-1] == stones[-2]:
                del stones[-1]
                del stones[-1]
            else:
                stones[-2] = stones[-1] - stones[-2]
                del stones[-1]
        if len(stones) == 0:
            return 0
        return stones[0]