Concept: 2D Arrays, sum(), Maximum

Logic:
1. Each row represents a customer.
2. Use sum(list1[i]) to calculate their total wealth.
3. Initialize max_wealth = 0.
4. Compare each customer's wealth with max_wealth.
5. Update if greater and return the maximum.
6. Mistakes I made:

- Used unnecessary nested loops (j).
- Initialized max_wealth as a list instead of an integer.
- Used unnecessary if-elif-else conditions.
Key takeaway: Finding a maximum can be done using a single loop and a running maximum variable
