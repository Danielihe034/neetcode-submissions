class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        current = len(digits) - 1
        while current >= 0 and digits[current] == 9:
            digits[current] = 0
            current -= 1

        if current < 0:
            digits.insert(0, 1)
        else:
            digits[current] += 1

        return digits

