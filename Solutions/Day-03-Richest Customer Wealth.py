class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        list1 = accounts
        max_wealth = 0

        for i in range(len(list1)):
            if sum(list1[i]) > max_wealth:
                max_wealth = sum(list1[i])

        return max_wealth
