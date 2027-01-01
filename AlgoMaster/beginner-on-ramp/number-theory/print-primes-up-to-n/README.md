<div align="center">

# Print All Primes Up to N \| DSA

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-2ea44f?style=flat-square) [![AlgoMaster](https://img.shields.io/badge/AlgoMaster-Problem%20page-2563eb?style=for-the-badge)](https://algomaster.io/learn/dsa/print-primes-up-to-n) 

</div>

## 📝 Problem statement

Given an integer `n`, return an array of all prime numbers `p` with `2 <= p <= n`, in increasing order.

A prime number is a whole number greater than 1 whose only divisors are 1 and itself. If there are no primes in range, return an empty array.

### **Example 1:**

**Input:** n = 10

**Output:** [2,3,5,7]

### **Example 2:**

**Input:** n = 1

**Output:** []

### **Constraints:**

- `0 <= n <= 10^6`.
- When `n < 2`, the answer is an empty array.

## 💻 Accepted solution

**python**

```python
class Solution:
    def isPrime(self, num: int) -> bool:
        if num <= 1:
            return False
        for i in range(2, int((num ** 0.5) + 1)):
            if num % i == 0:
                return False
        return True

    def primesUpTo(self, n: int) -> list[int]:
        result = []
        for num in range(2, n + 1):
            if self.isPrime(num):
                result.append(num)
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
| **Platform problem ID** | print-all-primes-up-to-n |
| **Canonical problem ID** | print-primes-up-to-n |
| **Difficulty** | Easy |
| **Main topic** | Beginner On-Ramp |
| **Subtopic** | Number Theory |
| **Phase** | Phase 0.5: Programming Basics |
| **Classification status** | Mapped |
| **Classification source** | curriculum-json |
| **AlgoMaster page** | https://algomaster.io/learn/dsa/print-primes-up-to-n |
| **Language** | python |
| **Approach** | Approach 3 |
| **Verdict** | Accepted |
| **Tests passed** | 38/38 |
| **Failed tests** | 0 |
| **Runtime** | 8.62 ms |
| **Memory** | 12.73 MB |
| **Last synced** | 2027-01-01 |

</details>

---
*Automatically synced by Code-push.*
