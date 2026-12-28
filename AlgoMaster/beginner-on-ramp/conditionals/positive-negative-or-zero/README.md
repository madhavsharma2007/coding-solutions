<div align="center">

# Positive, Negative, or Zero

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-2ea44f?style=flat-square) [![AlgoMaster](https://img.shields.io/badge/AlgoMaster-Problem%20page-2563eb?style=for-the-badge)](https://algomaster.io/learn/dsa/positive-negative-or-zero) 

</div>

## 📝 Problem statement

Given an integer `n`, classify it as positive, negative, or zero.

Return `"Positive"` if `n` is greater than 0, `"Negative"` if `n` is less than 0, and `"Zero"` if `n` equals 0.

### **Example 1:**

**Input:** n = 5

**Output:** "Positive"

### **Example 2:**

**Input:** n = 0

**Output:** "Zero"

### **Constraints:**

- `n` is an integer that fits in a 32-bit signed range.
- `n` can be negative, zero, or positive.

## 💻 Accepted solution

**python**

```python
class Solution:
    def classify(self, n: int) -> str:
        if(n == 0):
            return "Zero"
        elif(n > 0):
            return "Positive"
        else:
            return "Negative"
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
| **Platform problem ID** | positive-negative-or-zero |
| **Canonical problem ID** | positive-negative-or-zero |
| **Difficulty** | Easy |
| **Main topic** | Beginner On-Ramp |
| **Subtopic** | Conditionals |
| **Phase** | Phase 0.5: Programming Basics |
| **Classification status** | Mapped |
| **Classification source** | curriculum-json |
| **AlgoMaster page** | https://algomaster.io/learn/dsa/positive-negative-or-zero |
| **Language** | python |
| **Approach** | Approach 2 |
| **Verdict** | Accepted |
| **Tests passed** | 47/47 |
| **Failed tests** | 0 |
| **Runtime** | 0.56 ms |
| **Memory** | 12.84 MB |
| **Last synced** | 2026-12-28 |

</details>

---
*Automatically synced by Code-push.*
