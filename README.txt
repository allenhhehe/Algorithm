Personal LeetCode practice repository implemented in Python.

Goal: Master common algorithms and data structures, and prepare for technical interviews. Currently focusing on the Top 100 Liked Questions.

![LeetCode](https://img.shields.io/badge/LeetCode-000000?style=for-the-badge&logo=leetcode&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

## Code Structure

All solutions are currently in a single file `solutions.py` for easy viewing and management. Each problem is implemented as a separate class.

Example (Problem 1 - Two Sum):

```python
class Solution1:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []
Key Learnings

Hash maps are extremely powerful for problems involving existence checks or pairing.
Dummy head node simplifies linked list operations significantly.
Sliding window with a set is a classic pattern for substring problems without duplicates.
Center expansion is an efficient and intuitive way to find palindromic substrings.

More problems will be added continuously.
Feel free to star or fork if you find it helpful!
Contact
Questions or suggestions? Feel free to open an Issue or submit a Pull Request.
Happy coding!