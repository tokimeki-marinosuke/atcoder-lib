# このコードは以下のリポジトリを使用しています。
# https://github.com/tokimeki-marinosuke/atcoder-lib
import sys
input = sys.stdin.readline
def main():
    S = input()
    T = input()
    U = input()

    
    can_x=False
    for i in S:
        if U[0] == i:
            can_x=True
    can_y=False
    for i in T:
        if U[1] == i:
            can_y=True

    if can_x and can_y:
        print("Yes")
    else:
        print("No")



if __name__ == "__main__":
    main()
