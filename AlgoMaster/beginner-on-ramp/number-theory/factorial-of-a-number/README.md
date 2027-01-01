<div align="center">

# Factorial of a Number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-2ea44f?style=flat-square) [![AlgoMaster](https://img.shields.io/badge/AlgoMaster-Problem%20page-2563eb?style=for-the-badge)](https://algomaster.io/learn/dsa/factorial-of-a-number) 

</div>

## 📝 Problem statement

Given a non-negative integer `n`, return `n!`, the factorial of `n`.

The factorial is the product of all positive integers from `1` up to `n`, that is `n! = 1 x 2 x 3 x ... x n`. By definition, `0! = 1` and `1! = 1`.

### **Example 1:**

**Input:** n = 5

**Output:** 120

### **Example 2:**

**Input:** n = 0

**Output:** 1

### **Constraints:**

- `0 <= n <= 18`
- The result fits in a signed 64-bit integer and is exactly representable as a number.

## 💻 Accepted solution

**python**

```python
class Solution:
    def factorial(self, n: int) -> int:
        result = 1
        for i in range(1,n+1):
            result *= i
        return result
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
| **Platform problem ID** | factorial-of-a-number |
| **Canonical problem ID** | factorial-of-a-number |
| **Difficulty** | Easy |
| **Main topic** | Beginner On-Ramp |
| **Subtopic** | Number Theory |
| **Phase** | Phase 0.5: Programming Basics |
| **Classification status** | Mapped |
| **Classification source** | curriculum-json |
| **AlgoMaster page** | https://algomaster.io/learn/dsa/factorial-of-a-number |
| **Language** | python |
| **Approach** | Approach 3 |
| **Verdict** | Accepted |
| **Tests passed** | 21/21 |
| **Failed tests** | 0 |
| **Runtime** | 0.28 ms |
| **Memory** | 12.71 MB |
| **Last synced** | 2027-01-01 |

</details>

---
*Automatically synced by Code-push.*
