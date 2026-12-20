# coding: utf-8
# Your code here!

# このコードは以下のリポジトリを使用しています。
# https://github.com/tokimeki-marinosuke/atcoder-lib
from bisect import bisect_left, bisect_right
import sys
input = sys.stdin.readline
def main():
    N,K = map(int, input().split())
    # ここに処理を書く
    grid=[]
    for i in range(N):
        a,b=map(int, input().split())
        grid.append((a,b))
    #print(grid)
    array=[]
    ans=[0]*(N+1)
    for i in range(N):
        array.append(grid[i][0])
    for i in range(N):
        ans[i+1]=ans[i]+grid[i][1]
    #print(array)
    #print(ans)
    temp=0
    for i in range(N):
        if abs(array[i])>K:
            continue
        if array[i]<0:
            R=bisect_right(array,max(0,(K-abs(array[i]))+array[i]))
            #print(array[i],K-abs(array[i]),K-abs(array[i])+array[i])
            cnt=ans[R]-ans[i]
        else:
            L=bisect_left(array,min(0,array[i]-(K-abs(array[i]))))
            cnt=ans[i+1]-ans[L]
        temp=max(cnt,temp)
    print(temp)
if __name__ == "__main__":
    main()
