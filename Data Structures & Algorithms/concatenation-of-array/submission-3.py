
    # About creating a list of integers that's concatenated
class Solution:

    # Defines a method that accepts a list of integers (nums is the parameter where the list is accepted)
    # and returns a list of integers indicated by the arrow and List[int] (the list used to test your code is given by neetcode to test your code so you dont have to make a list to enter into that nums parameter)
    def getConcatenation(self, nums: List[int]) -> List[int]:
    # Creates an empty list with square brackets and not curly brackets, which are used by hashmaps
        ans = []     
        # Does this 2 times, but what does range do? and I think "for" is short for "for every"
        for i in range(2):
        # Goes through each VALUE in nums list parameter
            # and appends it to the end of ans
            for n in nums:
                ans.append(n)
        # Returns ans       
        return ans

        # Time complexity is O(n) because by going through the list twice it's O(2n) which simplfies to O(n)
        # Space complexity is O(n)