<div align="center">

# Swap Two Numbers

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-2ea44f?style=flat-square) [![AlgoMaster](https://img.shields.io/badge/AlgoMaster-Problem%20page-2563eb?style=for-the-badge)](https://algomaster.io/learn/dsa/swap-two-numbers) 

</div>

## 📝 Problem statement

Given two numbers `a` and `b`, swap their values and return the result as a two-element array `[b, a]`.

In other words, the value that started in `a` should appear in the second position, and the value that started in `b` should appear in the first position.

### **Example 1:**

**Input:** a = 5, b = 7

**Output:** [7,5]

### **Example 2:**

**Input:** a = -3, b = 9

**Output:** [9,-3]

### **Constraints:**

- Both `a` and `b` fit in the 32-bit signed integer range: `-2^31 <= a, b <= 2^31 - 1`.
- The values may be negative, zero, or equal to each other.

## 💻 Accepted solution

**python**

```python
class Solution:
    def swap(self, a: int, b: int) -> list[int]:
        a, b = b, a
        return [a,b]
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
| **Platform problem ID** | swap-two-numbers |
| **Canonical problem ID** | swap-two-numbers |
| **Difficulty** | Easy |
| **Main topic** | Beginner On-Ramp |
| **Subtopic** | Variables, I/O and Operators |
| **Phase** | Phase 0.5: Programming Basics |
| **Classification status** | Mapped |
| **Classification source** | curriculum-json |
| **AlgoMaster page** | https://algomaster.io/learn/dsa/swap-two-numbers |
| **Language** | python |
| **Approach** | Approach 3 |
| **Verdict** | Accepted |
| **Tests passed** | 50/50 |
| **Failed tests** | 0 |
| **Runtime** | 1.18 ms |
| **Memory** | 12.84 MB |
| **Last synced** | 2026-12-28 |

</details>

---
*Automatically synced by Code-push.*
