class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # this program return true when value is more than 1
        # it returns false if all the values are different
        # so we have a bag and a basket, the bag is the list, while the set to be created is the basket, where all the values will be kept and as they are put inside the basket, we check before putting inside the basket.
        made = set()
        for item in nums:
            if item in made:
               return True
            made.add(item)
        return False

""" indentation is as important as solving the question as well, because you might. The list given outside is what i was meant to use as well. always think out of the box. Unto, the next question please. Best of luck.
"""

        