# Minimum Cuts to Divide a Circle

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

A **valid cut** in a circle can be:

- A cut that is represented by a straight line that touches two points on the edge of the circle and passes through its center, or
- A cut that is represented by a straight line that touches one point on the edge of the circle and its center.

Some valid and invalid cuts are shown in the figures below.

Given the integer `n`, return *the **minimum** number of cuts needed to divide a circle into* `n` *equal slices*.

 

Original
Python
 **Example 1:** 

```
Input: n = 4
Output: 2
Explanation: 
The above figure shows how cutting the circle twice through the middle divides it into 4 equal slices.

```

 **Example 2:** 

```
Input: n = 3
Output: 3
Explanation:
At least 3 cuts are needed to divide the circle into 3 equal slices. 
It can be shown that less than 3 cuts cannot result in 3 slices of equal size and shape.
Also note that the first cut will not divide the circle into distinct parts.

```

 

 **Constraints:** 

- `1 <= n <= 100`

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 12.2 MB (beats 51.00%)  
**Submitted:** 2026-12-30T16:45:02.036Z  

```py
class Solution(object):
    def numberOfCuts(self, n):
        if (n % 2 == 0):
            return n // 2
        elif ( n == 1):
            return 0
        else:
            return n
        """
        :type n: int
        :rtype: int
        """
        
```

---

[View on LeetCode](https://leetcode.com/problems/minimum-cuts-to-divide-a-circle/)