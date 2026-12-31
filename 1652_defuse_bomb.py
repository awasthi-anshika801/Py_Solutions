class Solution:
    def solve(self, code, k):
        # 1- Bruteforce
        # n = len(code)
        # ans = []
        # temp = k
        # for i in range(n):
        #     sum = 0
        #     if temp>0:
        #         while k!=0:
        #             sum += code[(i+k)%n]
        #             k -= 1
        #         ans.append(sum)
        #         k = temp

        #     elif temp<0:
        #         while k!=0:
        #             sum += code[(i+k)%n]
        #             k += 1
        #         ans.append(sum)
        #         k = temp
        #     else:
        #         ans = [0]*n
        # return ans

        # 2- sliding window
        n = len(code)
        ans = [0] * n
        if k == 0:
            return ans
        if k > 0:
            l = 1
            r = k
        else:
            l = n + k
            r = n - 1
        sum = 0
        for i in range(l, r + 1):
            j = i % n
            sum += code[j]
        for x in range(n):
            ans[x] = sum
            sum += code[(r + 1) % n] - code[l % n]
            l += 1
            r += 1
        return ans

if __name__ == '__main__':
    code = list(map(int, input().strip().split(',')))
    k = int(input())
    obj = Solution()
    ans = obj.solve(code, k)
    print(ans)