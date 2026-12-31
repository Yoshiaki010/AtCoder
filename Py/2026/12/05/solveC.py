N = int(input())

A = []
for i in range(N):
    A.append(list(map(int,input().split())))

# 食べながらゴールまでの総和を求める
def eatMelonpan(sPos, num=0, eat=0, eatedPos=[[1]*N for _ in range(N)], nextPos=list()):
    x,y = sPos
    eatedPos[x][y] = 0
    eat += 1
    print(f"Eat at ({x},{y}) ({eat})")

    if x == N - 1 and y == N - 1:
        print(f"CompleateEat! at {eat} ({eat})")
        return eat

    # print("Serch Next EatPos")
    nextPos += serchNextPos(sPos, eatedPos, num)
    # print(nextPos)
    if len(nextPos) < 1:
        print(f"No CompleateEat... 0 ({eat})")
        return -1

    nextX,nextY = nextPos.pop(0)
    print(f"Move to ({nextX},{nextY}) ({eat})")
    return eatMelonpan((nextX,nextY), num + 1, eat, eatedPos, nextPos)

# 次に食べる位置を取得
def serchNextPos(nowPos, eatedPos, num):
    nextPos = list()
    x,y = nowPos
    now = A[x][y]
    # 上
    if 0 <= x - 1 and x - 1 < N:
        if eatedPos[x - 1][y] == 1 and canEat(now, A[x - 1][y], num):
            nextPos.append((x - 1, y))
    # 下
    if 0 <= x + 1 and x + 1 < N:
        if eatedPos[x + 1][y] == 1 and canEat(now, A[x + 1][y], num):
            nextPos.append((x + 1, y))
    # 左
    if 0 <= y - 1 and y - 1 < N:
        if eatedPos[x][y - 1] == 1 and canEat(now, A[x][y - 1], num):
            nextPos.append((x, y - 1))
    # 右
    if 0 <= y + 1 and y + 1 < N:
        if eatedPos[x][y + 1] == 1 and canEat(now, A[x][y + 1], num):
            nextPos.append((x,y + 1))

    return nextPos

# 食べる時の条件判定
def canEat(s, g, num):
    if num % 2 == 0:
        return s > g
    else:
        return s < g

print(eatMelonpan((0,0)))