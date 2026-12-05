class Solution:
  def hasDuplicate(self, nums: List[int]) -> bool:
      findMatch = set()
      for num in nums:
          if num in findMatch:
              return True
          findMatch.add(num)
      return False