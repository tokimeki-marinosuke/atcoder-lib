import sys
A,B=map(int,input().split())
cnt=1
S=0
S+=A
if (2*A)<=B:
  print(-1)
else:
  while True:
    if S>=B:
      print(cnt)
      sys.exit()
    cnt+=1
    A=A/2
    S+=A
