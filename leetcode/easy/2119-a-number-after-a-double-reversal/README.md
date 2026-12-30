# A Number After a Double Reversal

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

**Reversing** an integer means to reverse all its digits.

- For example, reversing `2021` gives `1202`. Reversing `12300` gives `321` as the **leading zeros are not retained**.

Given an integer `num`, **reverse** `num` to get `reversed1`, **then reverse** `reversed1` to get `reversed2`. Return `true` *if* `reversed2` *equals* `num`. Otherwise return `false`.

 

Original
Python
 **Example 1:** 

```
Input: num = 526
Output: true
Explanation: Reverse num to get 625, then reverse 625 to get 526, which equals num.

```

 **Example 2:** 

```
Input: num = 1800
Output: false
Explanation: Reverse num to get 81, then reverse 81 to get 18, which does not equal num.

```

 **Example 3:** 

```
Input: num = 0
Output: true
Explanation: Reverse num to get 0, then reverse 0 to get 0, which equals num.

```

 

 **Constraints:** 

- `0 <= num <= 106`

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 12.2 MB (beats 15.40%)  
**Submitted:** 2026-12-30T15:17:08.053Z  

```py
class Solution(object):
    def isSameAfterReversals(self, num):
        a = int(str(abs(num))[::-1])

        if(num == int(str(abs(a))[::-1])):
            return True
        else:
            return False
        """
        :type num: int
        :rtype: bool
        """
        
```

---

[View on LeetCode](https://leetcode.com/problems/a-number-after-a-double-reversal/)