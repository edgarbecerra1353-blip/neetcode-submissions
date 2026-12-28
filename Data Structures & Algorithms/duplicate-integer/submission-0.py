class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # My first try
        # ans = []

        # if nums[i] == ans[i + n]: 
        #     return true
        # else:
        #     return false

# Big O time complexity is that time is O(n) and space is O(n)
        # Creates a hashset named "hashset"
        hashset = set()

        # for loop that checks every n in list nums to see if current n value is in hashset to check for duplicates. If it is then return true and exit and 
        # end code run. If not then add n value to the hashset and keep
        # searching until list values in it ends and you return false
        for n in nums:
            if n in hashset:
                return True
            hashset.add(n)
        return False

        # "One distinction worth learning for interviews: Big O describes how an algorithm's resource requirements grow as its input size increases. It doesn't directly tell you how many seconds an algorithm takes."