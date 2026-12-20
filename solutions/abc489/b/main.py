# このコードは以下のリポジトリを使用しています。
# https://github.com/tokimeki-marinosuke/atcoder-lib
import sys
input = sys.stdin.readline
def main():
    N,M = map(int, input().split())

    # ここに処理を書く
    array=set()
    for i in range(M):
        A,B = map(int, input().split())
        if A <= B:
            array.add((A,B))
        else:
            array.add((B,A))
    print(len(array))


if __name__ == "__main__":
    main()
