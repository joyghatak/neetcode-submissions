class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        count = {}
        freq = {}

        for n in nums:
            count[n] = 1 + count.get(n, 0)

        for n, c in count.items():
            freq.setdefault(c, []).append(n)

        for i in range(max(freq), 0, -1):
            for n in freq.get(i, []):
                if i == 1:
                    return n