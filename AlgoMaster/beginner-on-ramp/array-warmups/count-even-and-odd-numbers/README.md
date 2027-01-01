<div align="center">

# Count Even and Odd Numbers

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-2ea44f?style=flat-square) [![AlgoMaster](https://img.shields.io/badge/AlgoMaster-Problem%20page-2563eb?style=for-the-badge)](https://algomaster.io/learn/dsa/count-even-and-odd-numbers) 

</div>

## 📝 Problem statement

Given an integer array `nums`, return a two-element array `[evenCount, oddCount]` where `evenCount` is how many elements are even and `oddCount` is how many are odd.

The array can be empty, in which case both counts are `0`. The values can be negative, and `0` counts as even.

### **Example 1:**

**Input:** nums = [1, 2, 3, 4]

**Output:** [2, 2]

### **Example 2:**

**Input:** nums = [-3, -2, 0]

**Output:** [2, 1]

### **Constraints:**

- `0 <= nums.length <= 10^4`
- `-2^31 <= nums[i] <= 2^31 - 1`
- The array may be empty, and values may be negative. `0` counts as even.

## 💻 Accepted solution

**python**

```python
class Solution:
    def count_even_odd(self, nums: List[int]) -> List[int]:
        even_count = 0
        odd_count = 0
        for i in nums:
            if i % 2 == 0:
                even_count += 1
            elif i % 2 != 0:
                odd_count += 1
        return [even_count, odd_count]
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
| **Platform problem ID** | count-even-and-odd-numbers |
| **Canonical problem ID** | count-even-and-odd-numbers |
| **Difficulty** | Easy |
| **Main topic** | Beginner On-Ramp |
| **Subtopic** | Array Warmups |
| **Phase** | Phase 0.5: Programming Basics |
| **Classification status** | Mapped |
| **Classification source** | curriculum-json |
| **AlgoMaster page** | https://algomaster.io/learn/dsa/count-even-and-odd-numbers |
| **Language** | python |
| **Approach** | Approach 2 |
| **Verdict** | Accepted |
| **Tests passed** | 50/50 |
| **Failed tests** | 0 |
| **Runtime** | 2.31 ms |
| **Memory** | 12.72 MB |
| **Last synced** | 2027-01-01 |

</details>

---
*Automatically synced by Code-push.*
