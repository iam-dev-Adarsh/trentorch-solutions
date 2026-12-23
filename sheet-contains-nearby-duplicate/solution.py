def contains_nearby_duplicate(nums,k):
    windows = set()
    for i,n in enumerate(nums):
        if n in windows:
            return True
        windows.add(n)
        if i >= k:
            windows.discard(nums[i - k])
    return False
