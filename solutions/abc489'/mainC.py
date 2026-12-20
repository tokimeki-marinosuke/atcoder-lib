# coding: utf-8
# Your code here!

# このコードは以下のリポジトリを使用しています。
# https://github.com/tokimeki-marinosuke/atcoder-lib
import sys
input = sys.stdin.readline
def main():
    N,Q = map(int, input().split())
    # ここに処理を書く
    array=[0]*(N+1)
    for _ in range(Q):
        a,b = map(int, input().split())
        array[a-1]+=1
        array[b]-=1
    #print(array)
    for i in range(1,N):
        array[i] += array[i-1]
    #print(array)
    for i in range(N):
        array[i]=array[i]%2
    cnt=0
    temp=0
    for i in range(N):
        if array[i]==0:
            cnt=0
        elif array[i]==1:
            cnt+=1
        if cnt>temp:
            temp=cnt
    #print(array)
    print(temp)

if __name__ == "__main__":
    main()
