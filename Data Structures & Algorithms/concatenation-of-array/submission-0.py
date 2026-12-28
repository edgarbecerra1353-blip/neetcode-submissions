class Solution:
    # About a list of integers
    ##corrected Defines a method that accepts a list of integers
    # and returns a list of integers (done so by neetcode to test code)
    def getConcatenation(self, nums: List[int]) -> List[int]:
    # Creates a an empty list
        ans = []     
      # Does this 2 times?
        for i in range(2):
        # All indexes in nums variable? Appends them to the end of the 
        # empty list

        ## Corrected comment: Goes through each VALUE in nums
            # and appends it to the end of ans
            for n in nums:
                ans.append(n)
        return ans