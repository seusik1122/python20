#1
scores = [85, 92, 78, 64, 99]
max =scores[0]
min = scores[0]
for i in scores:
  if max < i:
    max = i
  if min > i:
    min = i

print("최대 : ", max, "최소 : ", min)

#2
scores = [85, 92, 78, 64, 99]
max = max(scores)
min = min(scores)
avg = sum(scores) / len(scores)

print("최대 : ", max, "최소 : ", min, "평균 : ", avg)

#3
scores = [85, 92, 78, 64, 99]
pas = []

for i in scores:
  if i >= 80:
    pas.append(i)

print("합격점수 : ",pas, "합격수 : ", len(pas))

#4 [16, 12]

#5 
scores = [70, 85, 90]
total = 0         #total이 for안에 있으면 for이 계속 0으로 초기화됨
for s in scores:
    total += s
print(total)