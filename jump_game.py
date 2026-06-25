from typing import List

def canJump(self, nums: List[int]) -> bool:
    maxInd = 0

    for i,n in enumerate(nums):         
        if i > maxInd:
            return False
        maxInd = max(maxInd, i + n)
    
    return True

def printJumpGame(nums: List[int]) -> None:
    result = canJump(None, nums)
    print(f"{nums}: {result}")
    print("\n" + "-"*30 + "\n")

if __name__ == "__main__":
    nums = [0]
    printJumpGame(nums)  # Output: True

    nums = [0, 1]
    printJumpGame(nums)  # Output: False

    nums = [2,3,1,1,4]
    printJumpGame(nums)  # Output: True

    nums = [3,2,1,0,4]
    printJumpGame(nums)  # Output: False

    nums = [2, 0, 0]
    printJumpGame(nums)  # Output: True

    nums = [1, 0, 1, 0]
    printJumpGame(nums)  # Output: False
