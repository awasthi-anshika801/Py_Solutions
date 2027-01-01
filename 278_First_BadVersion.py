def isBadVersion(version: int) -> bool:
    return version >= bad


class Solution:
    def solve(self, n):
        l = 1
        r = n
        while l < r:
            mid = (l + r) // 2
            check = isBadVersion(mid)
            if check:
                r = mid
            else:
                l = mid + 1
        return l

if __name__ == '__main__':
    n = int(input())
    bad = int(input())
    obj = Solution()
    ans = obj.solve(n)
    print(ans)