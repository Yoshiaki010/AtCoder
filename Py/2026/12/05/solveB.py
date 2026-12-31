A,B = map(int,input().split())

def solve(a,b,x=1,ans=1):
    if b <= a * x:
        return ans
    else:
        x += 0.5 ** ans
        ans += 1
        return solve(a,b,x,ans)

if 2 * A <= B:
    print(-1)
else:
    print(solve(A,B))