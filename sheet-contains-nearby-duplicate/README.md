# Nearby Duplicate

Intermediate | dsa-sheet | hashing | hashing-patterns

Return `True` if there are two **different positions** `i` and `j` with `nums[i] == nums[j]` and `abs(i - j) <= k`. Otherwise return `False`.

The starter code compares every pair. It is correct but too slow. Make it fast.

### Examples

**Example 1**

Input:

```python
contains_nearby_duplicate([1, 2, 3, 1], 3)
```

Output:

```text
True
```

The two `1`s are 3 positions apart.

**Example 2**

Input:

```python
contains_nearby_duplicate([1, 2, 3, 1, 2, 3], 2)
```

Output:

```text
False
```

Equal values are always 3 positions apart, more than 2.

### Constraints

- `0 <= len(nums) <= 2 * 10**5`
- `0 <= k <= 2 * 10**5`
- `-10**9 <= nums[i] <= 10**9`
