
class Solution:
    def solve(self,timer):
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif 30 < timer <= 90:
            return "Red"
        else:
            return "Invalid"

if __name__ == '__main__':
    timer = int(input())
    obj = Solution()  #object creation
    ans = obj.solve(timer)
    print(ans)