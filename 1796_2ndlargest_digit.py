class Solution:
    def solve(self, s):
    # Approach 1- Bruteforce(with extra list and sorting)
        # num = []
        # new = list(s)
        # for i in range(len(new)):
        #     if new[i].isdigit():
        #         num.append(new[i])
        #     else:
        #         continue
        # num.sort()
        # n = len(num)
        # j = n-1
        # i = j-1
        # while j>0:
        #     if num[j] == num[i]:
        #         j -= 1
        #         i -= 1
        #     else:
        #         return int(num[i])
        # return -1

    # Approach 2- Optimize way in a single pass
        s1 = -1
        s2 = -1
        for x in s:
            if not x.isdigit():
                continue
            else:
                val = int(x)
                if val > s1:
                    s2 = s1
                    s1 = val
                elif s2 < val < s1:
                    s2 = val
        return s2


if __name__ == '__main__':
    s = input()
    obj = Solution()
    ans = obj.solve(s)
    print(ans)
