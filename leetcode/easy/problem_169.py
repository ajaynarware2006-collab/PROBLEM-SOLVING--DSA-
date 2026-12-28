#Majority Element
def majorityElement(nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        majorityelement = nums[0]
        count = 0

        for i in range(1,len(nums)):
            if count < 0 :
                majorityelement = nums[i]
                count = 0
                continue

            if nums[i] == majorityelement :
                count += 1

            else:
                count -= 1
        
        return majorityelement
    
print(majorityElement([0]))
print(majorityElement([6,5,6,5,6,5,6,6,5]))
print(majorityElement([-2,-2,-2,-2,3,3,3]))
print(majorityElement([1,2,1,2,1,2,1]))
print(majorityElement([1,2,1,2,1,2,1,2,2]))
print(majorityElement([4,4,2,4,3,4,4]))

# print(majorityElement([0,0,0,0,0,0,0,0,0]))
# print(majorityElement([0,1,2,3,4,5,6,7,8]))
# print(majorityElement([0,1,1,2,2,3,3,4,4,4]))
