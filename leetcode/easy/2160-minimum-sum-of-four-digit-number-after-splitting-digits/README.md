# Minimum Sum of Four Digit Number After Splitting Digits

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given a  **positive**  integer `num` consisting of exactly four digits. Split `num` into two new integers `new1` and `new2` by using the  **digits**  found in `num`.  **Leading zeros**  are allowed in `new1` and `new2`, and  **all**  the digits found in `num` must be used.

- For example, given num = 2932, you have the following digits: two 2's, one 9 and one 3. Some of the possible pairs [new1, new2] are [22, 93], [23, 92], [223, 9] and [2, 329].

Return  *the  **minimum**  possible sum of* `new1` *and* `new2`.

 

Original
Python
 **Example 1:** 

```
Input: num = 2932
Output: 52
Explanation: Some possible pairs [new1, new2] are [29, 23], [223, 9], etc.
The minimum sum can be obtained by the pair [29, 23]: 29 + 23 = 52.

```

 **Example 2:** 

```
Input: num = 4009
Output: 13
Explanation: Some possible pairs [new1, new2] are [0, 49], [490, 0], etc. 
The minimum sum can be obtained by the pair [4, 9]: 4 + 9 = 13.

```

 

 **Constraints:** 

- 1000 <= num <= 9999

## Solution

**Language:** Python  
**Runtime:** 1 ms (beats 5.15%)  
**Memory:** 12.2 MB (beats 62.37%)  
**Submitted:** 2026-11-14T16:27:18.047Z  

```py
class Solution(object):
    def minimumSum(self, num):
        arr = []
        while num > 0:
            arr.append(num % 10)
            num //= 10
        arr.sort()
        new1 = arr[0] * 10 + arr[3]
        new2 = arr[1] * 10 + arr[2]
        return(new1 + new2)        
```

---

[View on LeetCode](https://leetcode.com/problems/minimum-sum-of-four-digit-number-after-splitting-digits/)