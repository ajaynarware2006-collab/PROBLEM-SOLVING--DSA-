def maxArea( height):
        """
        :type height: List[int]
        :rtype: int
        """
        maxcapacity = float("-inf")
        lenth = len(height)-1
        left = 0
        right = len(height)-1
        while left < right:
            print(maxcapacity)
            if height[left] > height[right]:
                currentcapacity = lenth * height[right]
                maxcapacity = max(maxcapacity , currentcapacity)
                right -= 1
                lenth -= 1
            else:
                currentcapacity = lenth * height[left]
                maxcapacity = max(maxcapacity , currentcapacity)
                left += 1
                lenth -= 1
            print(currentcapacity)
            print()
        return maxcapacity
    
print(maxArea([1,8,6,2,5,4,8,3,7]))