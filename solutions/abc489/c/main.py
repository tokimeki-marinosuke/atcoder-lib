# このコードは以下のリポジトリを使用しています。
# https://github.com/tokimeki-marinosuke/atcoder-lib
from bisect import bisect_left, bisect_right
import sys
input = sys.stdin.readline

def main():
    N,Q = map(int,input().split())

    Start = []
    Last = []

    for _ in range(N):
        L,R = map(int,input().split())
        Start.append(L)
        Last.append(R)

    Start.sort()
    Last.sort()

    for _ in range(Q):
        S,E = map(int,input().split())

        cnt = bisect_right(Last, S)
        cnt += N - bisect_left(Start, E)

        print(cnt)

if __name__ == "__main__":
    main()