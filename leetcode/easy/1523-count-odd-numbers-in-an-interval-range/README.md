# Count Odd Numbers in an Interval Range

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two non-negative integers `low` and `high`. Return the *count of odd numbers between* `low` *and* `high` *(inclusive)*.

 

Original
Python
 **Example 1:** 

```
Input: low = 3, high = 7
Output: 3
Explanation: The odd numbers between 3 and 7 are [3,5,7].
```

 **Example 2:** 

```
Input: low = 8, high = 10
Output: 1
Explanation: The odd numbers between 8 and 10 are [9].
```

 

 **Constraints:** 

- `0 <= low <= high <= 10^9`

## Solution

**Language:** Python  
**Runtime:** 12 ms (beats 98.04%)  
**Memory:** 12.3 MB (beats 16.50%)  
**Submitted:** 2026-12-29T10:07:08.485Z  

```py
class Solution(object):
    def countOdds(self, low, high):
        return (high - low) // 2 + (1 if low % 2 != 0 or high % 2 != 0 else 0)

```

---

[View on LeetCode](https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/)