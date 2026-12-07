class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = set()

        for i, ch in enumerate(hamsters):
            if ch != 'H':
                continue
            if (i - 1) in buckets:
                continue
            if i + 1 < n and hamsters[i + 1] == '.':
                buckets.add(i + 1)
            elif i - 1 >= 0 and hamsters[i - 1] == '.':
                buckets.add(i - 1)
            else:
                return -1

        return len(buckets)

