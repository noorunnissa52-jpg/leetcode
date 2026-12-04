class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        n = len(password)

        # 1. Check missing types
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        missing = 3 - (has_lower + has_upper + has_digit)

        # 2. Find repeating groups like "aaa"
        repeats = []
        i = 0
        while i < n:
            j = i
            while j < n and password[j] == password[i]:
                j += 1
            length = j - i
            if length >= 3:
                repeats.append(length)
            i = j

        # Case 1: Too short
        if n < 6:
            return max(missing, 6 - n)

        # Case 2: Length OK (6 to 20)
        if n <= 20:
            replace = sum(length // 3 for length in repeats)
            return max(missing, replace)

        # Case 3: Too long (> 20)
        delete = n - 20

        # Use deletions to reduce replacements
        # Priority: len % 3 == 0 first, then 1, then 2
        # Because 1 delete saves 1 replace for mod 0,
        # 2 deletes save 1 replace for mod 1,
        # 3 deletes save 1 replace for mod 2

        # mod 0
        for k in range(len(repeats)):
            if delete == 0:
                break
            if repeats[k] >= 3 and repeats[k] % 3 == 0:
                repeats[k] -= 1
                delete -= 1

        # mod 1
        for k in range(len(repeats)):
            if delete == 0:
                break
            if repeats[k] >= 3 and repeats[k] % 3 == 1:
                take = min(2, delete)
                repeats[k] -= take
                delete -= take

        # remaining
        for k in range(len(repeats)):
            if delete == 0:
                break
            if repeats[k] >= 3:
                take = min(repeats[k] - 2, delete)
                repeats[k] -= take
                delete -= take

        replace = sum(length // 3 for length in repeats)
        return (n - 20) + max(missing, replace)