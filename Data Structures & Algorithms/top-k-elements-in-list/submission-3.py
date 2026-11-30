class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        arr = [(freq, num) for num, freq in count.items()]
        arr.sort(key=lambda pair: pair[0], reverse=True)

        return [pair[1] for pair in arr[:k]]
        




