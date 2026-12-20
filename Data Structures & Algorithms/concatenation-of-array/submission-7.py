class Solution:
    """
    Task: Return the concatenation of two nums arrays
    let me think some examples. like nums = [1,2,3]

    The length of output is 2n. n is the length of input array nums.
    Uhmn, we need to initialize the array for output

    Operations: Just Copy the elements of nums and concat the copy one and the another one.
    Time: O(n)
    Spcae: O(n)

    Initialize empty list
    Add 2 nums by iterating through the nums

    Points like: If you think problme is easy, you should write solutions more generic(汎用的)
    """
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # return nums + nums

        ans = []
        for _ in range(2):
            for n in nums:
                ans.append(n)

        return ans