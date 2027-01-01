<div align="center">

# Sum of All Elements \| DSA

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-2ea44f?style=flat-square) [![AlgoMaster](https://img.shields.io/badge/AlgoMaster-Problem%20page-2563eb?style=for-the-badge)](https://algomaster.io/learn/dsa/sum-of-array-elements) 

</div>

## 📝 Problem statement

Given an integer array `nums`, return the sum of all its elements.

If the array is empty, return `0`.

### **Example 1:**

**Input:** nums = [3, 9, 5]

**Output:** 17

### **Example 2:**

**Input:** nums = [-3, 10, -7, 4]

**Output:** 4

### **Constraints:**

- `0 <= nums.length <= 10^5`
- `-2^31 <= nums[i] <= 2^31 - 1`
- The array may be empty.

## 💻 Accepted solution

**python**

```python
class Solution:
    def array_sum(self, nums: List[int]) -> int:
        sum = 0
        for i in nums:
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
| **Platform problem ID** | sum-of-all-elements |
| **Canonical problem ID** | sum-of-array-elements |
| **Difficulty** | Easy |
| **Main topic** | Beginner On-Ramp |
| **Subtopic** | Array Warmups |
| **Phase** | Phase 0.5: Programming Basics |
| **Classification status** | Mapped |
| **Classification source** | curriculum-json |
| **AlgoMaster page** | https://algomaster.io/learn/dsa/sum-of-array-elements |
| **Language** | python |
| **Approach** | Approach 2 |
| **Verdict** | Accepted |
| **Tests passed** | 50/50 |
| **Failed tests** | 0 |
| **Runtime** | 1.18 ms |
| **Memory** | 12.97 MB |
| **Last synced** | 2027-01-01 |

</details>

---
*Automatically synced by Code-push.*
