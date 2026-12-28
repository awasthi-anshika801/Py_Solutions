class Solution:
    def solve(self, nums, diff):
        count = 0
        n = len(nums)
        i = 0
        j = 1
        k = 2
        while k < n:
            if j <= i:
                j = i + 1
            if k <= j:
                k = j + 1
            if k >= n:
                break

            d1 = nums[j] - nums[i]
            d2 = nums[k] - nums[j]

            if d1 == diff and d2 == diff:
                count += 1
                i += 1
                j += 1
                k += 1
            elif d1 < diff:
                j += 1
            elif d1 > diff:
                i += 1
            elif d2 < diff:
                k += 1
            else:
                j += 1
        return count

if __name__ == "__main__":
    nums = list(map(int, input().strip().split(',')))
    diff = int(input())
    obj = Solution()
    ans = obj.solve(nums,diff)
    print(ans)

