<div align="center">

# Prime Number Check

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-2ea44f?style=flat-square) [![AlgoMaster](https://img.shields.io/badge/AlgoMaster-Problem%20page-2563eb?style=for-the-badge)](https://algomaster.io/learn/dsa/prime-number-check) 

</div>

## 📝 Problem statement

Given an integer `n`, return `true` if `n` is a prime number and `false` otherwise.

A prime number is an integer greater than 1 that has no positive divisors other than 1 and itself. Any value of 1 or less, including 0 and negative numbers, is not prime.

### **Example 1:**

**Input:** n = 17

**Output:** true

### **Example 2:**

**Input:** n = 18

**Output:** false

### **Constraints:**

- `-2^31 <= n <= 2^31 - 1`
- `n` may be negative, zero, or positive.

## 💻 Accepted solution

**python**

```python
class Solution:
    def isPrime(self, n: int) -> bool:
        if n <= 1:
            return False
        for i in range(2,int((n**0.5)+1)):
            if n % i == 0:
                return False
        return True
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
| **Platform problem ID** | prime-number-check |
| **Canonical problem ID** | prime-number-check |
| **Difficulty** | Easy |
| **Main topic** | Beginner On-Ramp |
| **Subtopic** | Number Theory |
| **Phase** | Phase 0.5: Programming Basics |
| **Classification status** | Mapped |
| **Classification source** | curriculum-json |
| **AlgoMaster page** | https://algomaster.io/learn/dsa/prime-number-check |
| **Language** | python |
| **Approach** | Approach 4 |
| **Verdict** | Accepted |
| **Tests passed** | 50/50 |
| **Failed tests** | 0 |
| **Runtime** | 0.38 ms |
| **Memory** | 12.6 MB |
| **Last synced** | 2027-01-01 |

</details>

---
*Automatically synced by Code-push.*
