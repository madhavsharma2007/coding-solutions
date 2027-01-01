<div align="center">

# Count Digits in an Integer

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-2ea44f?style=flat-square) [![AlgoMaster](https://img.shields.io/badge/AlgoMaster-Problem%20page-2563eb?style=for-the-badge)](https://algomaster.io/learn/dsa/count-digits) 

</div>

## 📝 Problem statement

Given an integer `n`, return the number of digits in `n`.

Count the digits of the absolute value, so the sign of a negative number does not count. The number `0` has 1 digit.

### **Example 1:**

**Input:** n = 12345

**Output:** 5

### **Example 2:**

**Input:** n = -789

**Output:** 3

### **Constraints:**

- `-2^31 <= n <= 2^31 - 1`
- `n` may be negative, zero, or positive.

## 💻 Accepted solution

**python**

```python
class Solution:
    def countDigits(self, n: int) -> int:
        count = 0
        for i in str(n):
            if i.isdigit():
                count += 1
        return count
```

## 📂 Solution files

<!-- SOLUTION-FILES:START -->
- [`solution.py`](./solution.py)
<!-- SOLUTION-FILES:END -->

<details>
<summary>📋 Problem and submission metadata</summary>

| Field | Value |
|---|---|
| **Platform** | AlgoMaster |
| **Platform problem ID** | count-digits-in-an-integer |
| **Canonical problem ID** | count-digits |
| **Difficulty** | Easy |
| **Main topic** | Beginner On-Ramp |
| **Subtopic** | Loops |
| **Phase** | Phase 0.5: Programming Basics |
| **Classification status** | Mapped |
| **Classification source** | curriculum-json |
| **AlgoMaster page** | https://algomaster.io/learn/dsa/count-digits |
| **Language** | python |
| **Approach** | Approach 4 |
| **Verdict** | Accepted |
| **Tests passed** | 50/50 |
| **Failed tests** | 0 |
| **Runtime** | 0.62 ms |
| **Memory** | 12.84 MB |
| **Last synced** | 2027-01-01 |

</details>

---
*Automatically synced by Code-push.*
