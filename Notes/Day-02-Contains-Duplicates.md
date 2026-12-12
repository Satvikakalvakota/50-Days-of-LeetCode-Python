# Day 02 – Contains Duplicate
**Problem:** LeetCode #217  
**Topic:** Arrays  
**Language:** Python 3  
**Status:** Accepted
### Concept: Sets
Python's built-in `set()` stores only unique elements. Converting a list into a set automatically removes duplicates.
### Approach
- Find the length of the original list.
- Convert it into a set and find its length.
- Compare both lengths.
- Different lengths indicate duplicates (`True`); equal lengths indicate no duplicates (`False`).
### Main Takeaway
**The answer lies in the little tricks!**
Since the problem requires only a Boolean result, comparing the lengths of a list and its set provides a simple solution without identifying individual duplicate values.
A tricky yet fun problem that taught me the importance of choosing the right data structure!
