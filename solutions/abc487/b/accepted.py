import math
import sys
A,B=map(int,input().split())
cnt=0
if (2*A)>B:
  while True:
    cnt+=1
    if (A*(2-math.pow(1/2,cnt-1)))>=B:
      print(cnt)
      sys.exit()
else:
  print(-1)
