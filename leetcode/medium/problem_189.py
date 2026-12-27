#Rotate Array
def rotate(nums, k):
    if k == 0 or len(nums) == 0:
        return nums
    
    k = k % len(nums)
        
    left = 0
    right = len(nums) - 1
    
    while left < right :
        
        nums[left] , nums[right] = nums[right] , nums[left]
        left += 1
        right -= 1
        
    left = 0
    right = k-1
    while left < right :
        
        nums[left] , nums[right] = nums[right] , nums[left]
        left += 1
        right -= 1
    
    left = k
    right = len(nums) -1
    while left < right :
            
        nums[left] , nums[right] = nums[right] , nums[left]
        left += 1
        right -= 1
         
        
    return nums

# print(rotate([1, 2, 3, 4, 5, 6, 7], 3))

test_cases = [
    # Normal cases
    ([1, 2, 3, 4, 5, 6, 7], 3, [5, 6, 7, 1, 2, 3, 4]),
    ([1, 2, 3, 4, 5, 6, 7], 2, [6, 7, 1, 2, 3, 4, 5]),
    ([1, 2, 3, 4, 5], 1, [5, 1, 2, 3, 4]),

    # Boundary cases
    ([],0,[]),
    ([1], 0, [1]),
    ([1], 5, [1]),
    ([1, 2], 1, [2, 1]),
    ([1, 2, 3], 0, [1, 2, 3]),

    # K boundary cases
    ([1, 2, 3, 4, 5], 5, [1, 2, 3, 4, 5]),
    ([1, 2, 3, 4, 5], 6, [5, 1, 2, 3, 4]),
    ([1, 2, 3, 4, 5], 10, [1, 2, 3, 4, 5]),
    ([1, 2, 3, 4, 5], 12, [4, 5, 1, 2, 3]),

    # Larger arrays
    ([1, 2, 3, 4, 5, 6, 7, 8], 4, [5, 6, 7, 8, 1, 2, 3, 4]),
    ([1, 2, 3, 4, 5, 6, 7, 8], 7, [2, 3, 4, 5, 6, 7, 8, 1]),

    # Duplicate elements
    ([1, 1, 2, 2, 3, 3], 2, [3, 3, 1, 1, 2, 2]),
    ([5, 5, 5, 5], 2, [5, 5, 5, 5]),

    # Negative and mixed values
    ([-1, -100, 3, 99], 2, [3, 99, -1, -100]),
    ([-5, 0, 5, 10], 1, [10, -5, 0, 5]),

    # Single-element and zero rotation
    ([42], 100, [42]),
    ([10, 20, 30, 40], 0, [10, 20, 30, 40]),
]

for i, (nums, k, expected) in enumerate(test_cases, 1):
    result = rotate(nums.copy(), k)

    status = "PASS" if result == expected else "FAIL"

    print(f"Test {i}: {status}")

    if status == "FAIL":
        print("Expected:", expected)
        print("Got:", result)