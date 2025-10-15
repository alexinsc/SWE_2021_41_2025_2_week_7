from typing import List

def twoSum(nums: List[int], target: int) -> List[int]:
    final_index = []
    for i in range(0, len(nums)-1):
        for j in range(i+1,len(nums)):
            if (nums[i]+nums[j])==target:
                final_index.append(i)
                final_index.append(j)
                break
    print(final_index)
    return

