<div align="center">

# Second Largest Element

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-2ea44f?style=flat-square) [![AlgoMaster](https://img.shields.io/badge/AlgoMaster-Problem%20page-2563eb?style=for-the-badge)](https://algomaster.io/learn/dsa/second-largest-element) 

</div>

## 📝 Problem statement

Given an integer array `nums`, return the second largest **distinct** value in the array.

If the array does not contain a second distinct value, return `-1`. For example, `[5, 5, 4]` returns `4`, while `[5, 5, 5]` returns `-1` because every element is the same.

### **Example 1:**

**Input:** nums = [3, 9, 5]

**Output:** 5

### **Example 2:**

**Input:** nums = [5, 5, 5]

**Output:** -1

### **Constraints:**

- `1 <= nums.length <= 10^5`
- `-2^31 <= nums[i] <= 2^31 - 1`
- The second largest refers to the second largest distinct value. Duplicates of the maximum do not count.

## 💻 Accepted solution

**python**

```python
from typing import List


class Solution:

    def second_largest(self, nums: List[int]) -> int:
        unique_nums = sorted(set(nums))
        return unique_nums[-2] if len(unique_nums) >= 2 else -1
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
| **Platform problem ID** | second-largest-element |
| **Canonical problem ID** | second-largest-element |
| **Difficulty** | Easy |
| **Main topic** | Beginner On-Ramp |
| **Subtopic** | Array Warmups |
| **Phase** | Phase 0.5: Programming Basics |
| **Classification status** | Mapped |
| **Classification source** | curriculum-json |
| **AlgoMaster page** | https://algomaster.io/learn/dsa/second-largest-element |
| **Language** | python |
| **Approach** | Approach 3 |
| **Verdict** | Accepted |
| **Tests passed** | 50/50 |
| **Failed tests** | 0 |
| **Runtime** | 2.19 ms |
| **Memory** | 12.98 MB |
| **Last synced** | 2027-01-01 |

</details>

---
*Automatically synced by Code-push.*
