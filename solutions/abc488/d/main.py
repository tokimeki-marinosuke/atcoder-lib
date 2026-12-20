# このコードは以下のリポジトリを使用しています。
# https://github.com/tokimeki-marinosuke/atcoder-lib
import sys
input = sys.stdin.readline
def main():
    N = int(input())
    P = list(map(int, input().split()))

    array=[]
    # ここに処理を書く
    for i in range(N):
        array.append([i+1])

    for _ in range(N):
        array2 = [[] for _ in range(N)]
        for i,j in enumerate(P):
            array2[j-1].extend(array[i])
        array=array2
    ans = 0
    for room in array:
        n = len(room)
        ans += n*(n-1)//2
    print(ans)

if __name__ == "__main__":
    main()
