Problem: Check whether two strings are anagrams of each other.

My approach:
1. Compare lengths: If len(s) != len(t), return False.
2. Compare characters: Iterate through the characters of both strings.
3. Compare frequencies: Check whether each character occurs the same number of times in both strings.
4. If all conditions are satisfied, return True.
Key learnings:
- Anagrams contain the same characters with the same frequencies, but in a different order.
- count() helps compare character occurrences.
- Length comparison is a quick first check.
- Debugging is part of problem-solving!
Mistakes & Debugging:
- Initially, a few test cases worked, but Case 2 failed.
- Case 1 and Case 3 passed, which helped narrow down the issue.
- I revisited my character comparison and frequency-checking logic and corrected the mistakes.
Today's takeaway 💡

Don't just compare characters. Compare their frequencies too.

Anagram = Same characters + Same frequency + Different order.
