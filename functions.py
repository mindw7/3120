def second_largest(nums):
    largest = nums[0]
    second = nums[1]

    if second > largest:
        largest, second = second, largest

    for n in nums :
        if n > largest:
            second = largest
            largest = n
        elif n > second:
            second = n

    return second


nums = [1,2,3,4,5,6]

print(second_largest(nums))

  
