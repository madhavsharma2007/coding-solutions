<div align="center">

# Average of Array Elements

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-2ea44f?style=flat-square) [![AlgoMaster](https://img.shields.io/badge/AlgoMaster-Problem%20page-2563eb?style=for-the-badge)](https://algomaster.io/learn/dsa/average-of-array-elements) 

</div>

## 📝 Problem statement

Given a non-empty integer array `nums`, return the average (arithmetic mean) of its elements as a floating-point number.

The average is the sum of all elements divided by the number of elements.

### **Example 1:**

**Input:** nums = [2, 4, 6]

**Output:** 4

### **Example 2:**

**Input:** nums = [1, 2]

**Output:** 1.5

### **Constraints:**

- `1 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`
- The array is never empty, so a division by zero cannot happen.

## 💻 Accepted solution

**python**

```python
class Solution:
    def array_average(self, nums: List[int]) -> float:
        sum = 0
        count = 0
        for i in nums:
            sum += i
            count += 1
        ave = sum / count
        return ave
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
| **Platform problem ID** | average-of-array-elements |
| **Canonical problem ID** | average-of-array-elements |
| **Difficulty** | Easy |
| **Main topic** | Beginner On-Ramp |
| **Subtopic** | Array Warmups |
| **Phase** | Phase 0.5: Programming Basics |
| **Classification status** | Mapped |
| **Classification source** | curriculum-json |
| **AlgoMaster page** | https://algomaster.io/learn/dsa/average-of-array-elements |
| **Language** | python |
| **Approach** | Approach 2 |
| **Verdict** | Accepted |
| **Tests passed** | 50/50 |
| **Failed tests** | 0 |
| **Runtime** | 2.5 ms |
| **Memory** | 12.84 MB |
| **Last synced** | 2027-01-01 |

</details>

---
*Automatically synced by Code-push.*
