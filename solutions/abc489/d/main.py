# このコードは以下のリポジトリを使用しています。
# https://github.com/tokimeki-marinosuke/atcoder-lib
import sys
input = sys.stdin.readline
def main():
    N = int(input())
    A = list(map(int, input().split()))

    # ここに処理を書く
    array=[0]*(N+1)
    for i in range(N):
        array[A[i]-1]+=1
    print(array)


if __name__ == "__main__":
    main()
