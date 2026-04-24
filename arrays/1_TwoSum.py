
def twoSum(nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        for i in range(len(nums)-1):
            for j in range(len(nums)):
                if nums[i] + nums[j] == target and i != j:
                    return [i, j]
#print(twoSum([2, 7, 11, 15], 9))  # O(n^2) time complexity and O(1) space complexity

#Optimal Solution
def twoSums(nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        hash_map = {}
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in hash_map:
                return [hash_map[complement], i]
            hash_map[nums[i]] = i
print(twoSums([2, 7, 11, 15], 9)) # O(n) time complexity and O(n) space complexity