def find_max_number(nums):
    max = nums[0] #1
    for item in nums:
        if item>max:
            max=item
    print(max)

    find_max_number(1,2,4,7,10)