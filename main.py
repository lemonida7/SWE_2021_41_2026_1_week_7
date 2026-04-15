from typing import List

def twoSum(nums: List[int], target: int) -> List[int]:
    a = {}

    for i, n in enumerate(nums):
        answer = target - n

        if answer in a:
            return [a[answer], i]

        a[n] = i