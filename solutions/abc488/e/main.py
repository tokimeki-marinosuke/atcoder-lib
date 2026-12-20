# このコードは以下のリポジトリを使用しています。
# https://github.com/tokimeki-marinosuke/atcoder-lib
import sys
input = sys.stdin.readline
import itertools

def main():
    N,K = map(int,input().split())
    A = list(map(int, input().split()))


    # ここに処理を書く
    c=list(itertools.combinations_with_replacement(A,2))
    #print(c)
    array=[]
    for x,y in c:
        array.append((x+y)/2)
    array.sort()
    print(int(array[K-1]))
if __name__ == "__main__":
    main()
