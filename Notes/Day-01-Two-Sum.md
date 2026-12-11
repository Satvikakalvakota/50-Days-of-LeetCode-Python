
# Day 01 – Two Sum (#1)

**Topic:** Arrays  
**Language:** Python 3

## 1. Nested Loops and Range

Understood how to use nested loops to check the remaining elements in a list.

```python
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
```

## 2. Finding the Target

Used a variable `total` to store the sum of two elements and checked whether it matched the given target.

```python
total = nums[i] + nums[j]

if total == target:
    return [i, j]
```

## 3. Main Takeaway

Understood that `i` should represent the first index and `j` should represent the second index, rather than treating `i` and `i + 1` directly as the two indices.

Using `j` in a nested loop allows us to check all the remaining elements for every `i`.

## Status

Accepted
