def two_array(nums, Need):
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):   
            if nums[i] + nums[j] == Need:
                return [i, j]


nums = [2, 7, 11, 15]
Need = 9
print(two_array(nums, Need))  
