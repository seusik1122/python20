#1
result = 0
for i in range(1, 11):
  result = result + i

print(result)

#2
num = int(input("단 입력 : "))
result = 0
for i in range(1, 9):
  print(num + " x " + i + " = " + (num * i))

#3
for i in range(1, 31):
  if i % 3 == 0:
    print(i)

#T1
price = int(input("가격 : "))
num = int(input("수량 : "))
total = price * num

if total >= 50000:
  print("가격 : ",total - (total * 0.1))
else:
  print("가격 : ", total)

#T2. 3 2 3.4 다음줄 False

#T3.
temperature = float(input("기온 입력 : "))

if temperature >= 30:
  print("폭염주의")
elif temperature <= 0:
  print("얼음주의")
else:
  print("보통")

#T4.
age = int(input("나이: "))   #input은 기본 str로 저장됨
if age >= 19:                #if 맨 뒤 :가 빠짐
  print("성인")