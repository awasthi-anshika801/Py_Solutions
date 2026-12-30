from collections import Counter

class Solution:
    def solve(self, arr, k):
    # Approach 1: Counter + extra list of distinct strings
        dist = []
        new = Counter(arr)
        for key, val in new.items():
            if val == 1:
                dist.append(key)
            else:
                continue
        if len(dist) < k:
            return ""
        i = 0
        n = len(dist) - 1
        while i < n:
            if i != k - 1:
                i += 1
            else:
                return dist[i]
        return dist[i]

    # Approach 2- without while loop
    # dist = []
    # new = Counter(arr)
    # for key, val in new.items():
    #     if val == 1:
    #         dist.append(key)
    #     else:
    #         continue
    # if len(dist) < k:
    #     return ""
    # return dist[k - 1]


    # Approach 3- Counter + decrement k (no extra list)
    # count = Counter(arr)
    # for s in arr:
    #     if count[s] == 1:
    #         k -= 1
    #         if k == 0:
    #             return s
    #     else:
    #         continue
    # return ""




if __name__ == '__main__':
    arr = list(map(str, input().strip().split(',')))
    k = int(input())
    obj = Solution()
    ans = obj.solve(arr,k)
    print(ans)