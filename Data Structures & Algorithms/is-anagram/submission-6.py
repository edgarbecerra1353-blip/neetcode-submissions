class Solution:
    #Constraints tell you what the inputs provided by Neetcode to test your code will be like. Tnis helps you with knowing efficient your algorithm should be and what to check for, etc.


    # Yes. def defines a function, but because this function is defined inside a class and used as an      instance method, we call it a method.

    #self refers to the current object (instance) of a class.
    #It allows a method to access variables and other methods belonging to that particular object.
    def isAnagram(self, s: str, t: str) -> bool:
        
        #checks whether the strings are the same length to decide whether to stop before even starting
        if len(s) != len(t):
            return False

        #creates 2 hashmaps with names in one single statement using a comma! They are then based on the def above (s and t?), uses curly brackets for hashmaps as opposed to square brackets for hashsets
        countS,countT = {}, {}


        #The loop goes through every index of both strings and counts how many times each character appears. I think index is the part with the square brackets and s for string specific and i for index?
        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i], 0)
            #s[i]	Character at index i
            # countS.get(s[i], 0)	Gets the character's current count, or 0 if it doesn't exist
            # 1 +	Increases the count by one
            # countS[s[i]] =	Stores the updated count in the hash map
            # Same process is done below in this other statement
            countT[t[i]] = 1 + countT.get(t[i], 0)


        #The loop checks whether the count of "a" letter matches and then whether the count of "b" letter matches, etc.
# "Iterates through each character (key) in countS
# and compares its frequency in both hash maps.
# If a character is missing from countT, .get() returns 0.
# If any character count differs, return False.""
        for c in countS:
            if countS[c] != countT.get(c, 0):
                return False


        #ends things after checking whether every part of the string is an anagram of the other
        #using hashmaps and if verified that they are, then True is returned. Be sure to capitalize True when using it as a Boolean value
        return True