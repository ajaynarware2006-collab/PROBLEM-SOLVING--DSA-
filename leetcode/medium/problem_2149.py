#Rearrange Array Elements by Sign
def rearrangeArray(nums):
    """
    :type nums: List[int]
    :rtype: List[int]
    """
    pp = 0
    np = 1
    newarr = [None]*len(nums)
    
    for i in range(len(nums)):
        print(np,pp,newarr)
        if nums[i] > 0:
            
            newarr[pp] = nums[i]
            pp += 2
                
                          
        if nums[i] < 0:
            
            newarr[np] = nums[i]
            np += 2
                
    return newarr
            
            

print(rearrangeArray([2,4,6,-2,-4,-6]))
print(rearrangeArray([-10,5,-20,15,-30,25]))
# print(rearrangeArray([3,1,-2,-5,2,-4]))
# print(rearrangeArray([1,-1]))
# print(rearrangeArray([10,-10,20,-20,30,-30]))
# print(rearrangeArray([999,-999,500,-500]))
# print(rearrangeArray([8,9,-8,-9,10,-10]))
# print(rearrangeArray([1,-2,3,-4,5,-6,7,-8]))