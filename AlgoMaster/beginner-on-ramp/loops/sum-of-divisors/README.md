<div align="center">

# Sum of All Divisors of a Number \| DSA

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-d29922?style=flat-square) [![AlgoMaster](https://img.shields.io/badge/AlgoMaster-Problem%20page-2563eb?style=for-the-badge)](https://algomaster.io/learn/dsa/sum-of-divisors) 

</div>

## 📝 Problem statement

Given a positive integer `n`, return the sum of all of its divisors, including `1` and `n` itself.

A divisor of `n` is any positive integer that divides `n` with no remainder. For example, the divisors of `12` are `1, 2, 3, 4, 6, 12`, and their sum is `28`.

### **Example 1:**

**Input:** n = 12

**Output:** 28

### **Example 2:**

**Input:** n = 6

**Output:** 12

### **Constraints:**

- `1 <= n <= 10^6`.
- The sum fits in a 32-bit integer at this range, but use a 64-bit accumulator to stay safe against larger inputs.

## 💻 Accepted solution

**python**

```python
class Solution:
    def sumOfDivisors(self, n: int) -> int:
        sum = 0
        for i in range(1,n+1):
            if (n % i == 0):
                sum += i
        return sum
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
| **Platform problem ID** | sum-of-all-divisors-of-a-number |
| **Canonical problem ID** | sum-of-divisors |
| **Difficulty** | Medium |
| **Main topic** | Beginner On-Ramp |
| **Subtopic** | Loops |
| **Phase** | Phase 0.5: Programming Basics |
| **Classification status** | Mapped |
| **Classification source** | curriculum-json |
| **AlgoMaster page** | https://algomaster.io/learn/dsa/sum-of-divisors |
| **Language** | python |
| **Approach** | Approach 3 |
| **Verdict** | Accepted |
| **Tests passed** | 48/48 |
| **Failed tests** | 0 |
| **Runtime** | 35.49 ms |
| **Memory** | 12.59 MB |
| **Last synced** | 2027-01-01 |

</details>

---
*Automatically synced by Code-push.*
