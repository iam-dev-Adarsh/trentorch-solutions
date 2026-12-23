# Top K Frequent Values

Intermediate | dsa-sheet | hashing | hashing-patterns

Return the `k` **most frequent** values of `nums`, from the most frequent to the least. If two values have the same frequency, the **smaller value** comes first. If there are fewer than `k` different values, return all of them.

### Examples

**Example 1**

Input:

```python
top_k_frequent([1, 1, 1, 2, 2, 3], 2)
```

Output:

```text
[1, 2]
```

`1` appears 3 times, `2` appears 2 times.

**Example 2**

Input:

```python
top_k_frequent([4, 5, 5, 4], 1)
```

Output:

```text
[4]
```

`4` and `5` tie, so the smaller value wins.

### Constraints

- `0 <= len(nums) <= 3 * 10**5`
- `0 <= k <= 3 * 10**5`
- `-10**9 <= nums[i] <= 10**9`
