# Find the Maximum Achievable Number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two integers, `num` and `t`. A **number** `x` is **achievable** if it can become equal to `num` after applying the following operation **at most** `t` times:

- Increase or decrease `x` by `1`, and *simultaneously* increase or decrease `num` by `1`.

Return the **maximum** possible value of `x`.

 

Original
Python
 **Example 1:** 

 **Input:** num = 4, t = 1

 **Output:** 6

 **Explanation:** 

Apply the following operation once to make the maximum achievable number equal to `num`:

- Decrease the maximum achievable number by 1, and increase `num` by 1.

 **Example 2:** 

 **Input:** num = 3, t = 2

 **Output:** 7

 **Explanation:** 

Apply the following operation twice to make the maximum achievable number equal to `num`:

- Decrease the maximum achievable number by 1, and increase `num` by 1.

 

 **Constraints:** 

- `1 <= num, t <= 50`

## Solution

**Language:** Python  
**Runtime:** 4 ms (beats 23.48%)  
**Memory:** 12.3 MB (beats 15.23%)  
**Submitted:** 2026-12-30T15:47:15.026Z  

```py
class Solution(object):
    def theMaximumAchievableX(self, num, t):
        return num + 2 * t
        """
        :type num: int
        :type t: int
        :rtype: int
        """
        
```

---

[View on LeetCode](https://leetcode.com/problems/find-the-maximum-achievable-number/)