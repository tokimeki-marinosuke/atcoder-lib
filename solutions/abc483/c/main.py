N,M=map(int,input().split())

elec =[0 for _ in range(N)]
delec =[list() for _ in range(N)]

AB=[]
for i in range(M):
  AB.append(list(map(int,input().split())))
  elec[AB[i][0]-1]+=1
  delec[AB[i][0]-1].append(AB[i][1]-1)

first = elec.index(max(elec))

temp = elec[first]
elec[first] = -1

second = elec.index(max(elec))

elec[first] = temp

for i in range(N):
  if i == first:
    winner = second
  else:
    winner = first
  for j in delec[i]:
    elec[i]-=1
    elec[j]+=1
  for j in delec[i]:
    if elec[j] > elec[winner]or (elec[j] == elec[winner] and j < winner):
      winner = j
  print(winner+1)
  for j in delec[i]:
    elec[i]+=1
    elec[j]-=1
  