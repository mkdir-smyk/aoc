import heapq
from collections import Counter

idList = []
while True:
    line = input()
    if not line:
        break
    idList.append(int(line))



counts = Counter(idList)
top_3 = heapq.nsmallest(3, counts.keys(), key=counts.get)

ans=1

for id in top_3:
    ans*= id

print(ans)



