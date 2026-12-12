# このコードは以下のリポジトリを使用しています。
# https://github.com/tokimeki-marinosuke/atcoder-lib
import sys

def main():
    N = int(input())
    S = list(input())

    # ここに処理を書く
    one_am=S.count('1')
    ans=[one_am]*(N-one_am+1)
    cnt=0
    for i in range(one_am):
        if S[i]=='1':
            cnt+=1
    ans[0]=one_am-cnt
    for i in range(1,N-one_am+1):
        cnt=0
        #print(i-1,i+one_am-1)
        if S[i+one_am-1]=='1':
            if S[i-1]=='0':
                cnt=-1
        elif S[i+one_am-1]=='0':
            if S[i-1]=='1':
                cnt=1
        #print(cnt)
        ans[i]=ans[i-1]+cnt
    print(min(ans))

if __name__ == "__main__":
    main()
