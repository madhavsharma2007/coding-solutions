<div align="center">

# Largest Element in an Array \| DSA

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-2ea44f?style=flat-square) [![AlgoMaster](https://img.shields.io/badge/AlgoMaster-Problem%20page-2563eb?style=for-the-badge)](https://algomaster.io/learn/dsa/largest-element-in-array) 

</div>

## 📝 Problem statement

Given a non-empty integer array `nums`, return the largest element in the array.

The array can contain negative numbers, and the maximum value may appear more than once. In either case, return that maximum value.

### **Example 1:**

**Input:** nums = [3, 9, 5]

**Output:** 9

### **Example 2:**

**Input:** nums = [-5, -2, -9]

**Output:** -2

### **Constraints:**

- `1 <= nums.length <= 10^4`
- `-2^31 <= nums[i] <= 2^31 - 1`
- The array is non-empty, and the maximum value may appear more than once.

## 💻 Accepted solution

**python**

```python
class Solution:
    def largest_element(self, nums: List[int]) -> int:
        largest_num = nums[0]
        for i in nums:
            if i > largest_num:
                largest_num = i
        return largest_num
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
| **Platform problem ID** | largest-element-in-an-array |
| **Canonical problem ID** | largest-element-in-array |
| **Difficulty** | Easy |
| **Main topic** | Beginner On-Ramp |
| **Subtopic** | Array Warmups |
| **Phase** | Phase 0.5: Programming Basics |
| **Classification status** | Mapped |
| **Classification source** | curriculum-json |
| **AlgoMaster page** | https://algomaster.io/learn/dsa/largest-element-in-array |
| **Language** | python |
| **Approach** | Approach 2 |
| **Verdict** | Accepted |
| **Tests passed** | 50/50 |
| **Failed tests** | 0 |
| **Runtime** | 1.61 ms |
| **Memory** | 12.99 MB |
| **Last synced** | 2027-01-01 |

</details>

---
*Automatically synced by Code-push.*
