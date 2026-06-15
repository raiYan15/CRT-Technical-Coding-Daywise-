# LeetCode Study Notes

This file summarizes the solutions in this folder and focuses on the main idea behind each one, the technique used, and the time/space complexity.

---

## 1752. Check if Array Is Sorted and Rotated

**Idea:** Count how many times an element is greater than the next element in a circular scan.

**Why it works:**
- A sorted and rotated array can have at most one "drop" point.
- The wrap-around comparison uses `nums[(i + 1) % n]` so the last element is compared with the first.

**Complexity:**
- Time: `O(n)`
- Space: `O(1)`

**Edge cases:**
- Already sorted arrays should return `True`.
- Arrays with more than one drop should return `False`.

---

## 179. Largest Number

**Idea:** Convert numbers to strings and sort them using a custom comparator.

**Key rule:**
- For two strings `a` and `b`, compare `a + b` and `b + a`.
- If `a + b` is larger, `a` should come first.

**Important detail:**
- If the final result starts with `'0'`, return `'0'` instead of something like `'000'`.

**Complexity:**
- Time: `O(n log n)`
- Space: `O(n)`

**Edge cases:**
- All values may be zero.
- Numbers with different lengths can still be compared correctly using concatenation.

---

## 219. Contains Duplicate II

**Idea:** Check whether any duplicate values appear within distance `k`.

**Current approach:**
- Brute-force nested loops compare every pair.

**Complexity:**
- Time: `O(n^2)`
- Space: `O(1)`

**Edge cases:**
- `k = 0` means no valid pair can exist unless the same index is reused, which is not allowed.
- Larger arrays will be slow with this approach.

**Study note:**
- This problem is often optimized with a hash map or sliding window.

---

## 26. Remove Duplicates from Sorted Array

**Idea:** Use a slow pointer `k` to track the position for the next unique number.

**How it works:**
- Since the array is sorted, duplicates are adjacent.
- Copy only when the current value differs from the last unique value.

**Complexity:**
- Time: `O(n)`
- Space: `O(1)`

**Edge cases:**
- Empty array returns `0`.
- All values the same returns `1`.

---

## 27. Remove Element

**Idea:** Use a write pointer to overwrite values equal to `val`.

**How it works:**
- Scan the array once.
- Copy only values that are not equal to `val`.
- Return the count of kept elements.

**Complexity:**
- Time: `O(n)`
- Space: `O(1)`

**Edge cases:**
- If every element equals `val`, the result length is `0`.
- If no element equals `val`, the array stays the same.

---

## 283. Move Zeroes

**Idea:** Compact all non-zero values to the front, then fill the rest with zeros.

**How it works:**
- First pass: write all non-zero values in order.
- Second pass: fill remaining positions with `0`.

**Complexity:**
- Time: `O(n)`
- Space: `O(1)`

**Edge cases:**
- Arrays with no zeroes remain unchanged.
- Arrays with only zeroes remain unchanged too.

---

## 344. Reverse String

**Idea:** Swap characters from both ends using two pointers.

**How it works:**
- Move `left` forward and `right` backward.
- Swap until the pointers meet.

**Complexity:**
- Time: `O(n)`
- Space: `O(1)`

**Edge cases:**
- Empty list or one-character list does nothing.
- Works in-place, which is the LeetCode requirement.

---

## 35. Search Insert Position

**Idea:** Standard binary search, but return the insertion index if the target is not found.

**How it works:**
- If target exists, return its index.
- Otherwise, return `left`, which becomes the correct insert position.

**Complexity:**
- Time: `O(log n)`
- Space: `O(1)`

**Edge cases:**
- Target smaller than all elements returns `0`.
- Target larger than all elements returns `len(nums)`.

---

## 455. Assign Cookies

**Idea:** Greedily give the smallest available cookie that can satisfy the least greedy child.

**How it works:**
- Sort both lists.
- Use two pointers to match children and cookies.
- Increase the child pointer only when the current cookie is big enough.

**Complexity:**
- Time: `O(n log n + m log m)`
- Space: `O(1)` or `O(log n)` depending on sorting implementation

**Edge cases:**
- Not enough cookies means some children stay unsatisfied.
- Extra large cookies should be saved for the greediest remaining child.

---

## 503. Next Greater Element II

**Idea:** Use a monotonic stack and simulate the circular array by looping twice.

**How it works:**
- Traverse `2 * n` times.
- Use the stack to store indices whose next greater element is not found yet.
- When a larger value appears, resolve earlier indices.
- Only push original indices during the first pass.

**Complexity:**
- Time: `O(n)`
- Space: `O(n)`

**Edge cases:**
- If no greater number exists, the answer stays `-1`.
- Circular behavior is handled by `% n`.

---

## 53. Maximum Subarray

**Idea:** Kadane’s algorithm — keep the best subarray ending at the current index.

**How it works:**
- `current_sum` = max(current value, current value + previous sum)
- `max_sum` tracks the best answer seen so far.

**Complexity:**
- Time: `O(n)`
- Space: `O(1)`

**Edge cases:**
- All negative numbers: answer is the largest negative number.
- Single-element array: answer is that element.

---

## 704. Binary Search

**Idea:** Standard binary search on a sorted array.

**How it works:**
- Compare the middle element with the target.
- Narrow the search space to the left or right half.
- Return `-1` when the target is missing.

**Complexity:**
- Time: `O(log n)`
- Space: `O(1)`

**Edge cases:**
- Empty array returns `-1`.
- Target at the beginning or end should still be found correctly.

---

## Quick pattern recap

- **Two pointers:** 1752, 26, 27, 283, 344, 455
- **Binary search:** 35, 704
- **Greedy:** 455
- **Stack / monotonic stack:** 503
- **Kadane’s algorithm:** 53
- **Custom sorting:** 179
- **Brute force duplicate check:** 219

## Best things to remember

- Sorted arrays often invite **two pointers** or **binary search**.
- If a problem asks for the "largest" arrangement of numbers, try **string concatenation comparison**.
- If a result must be done **in-place**, watch for pointer-based overwrite solutions.
- Circular array problems often use **`i % n`**.
- For "next greater" style problems, think **monotonic stack**.
