#1
count = 1
num = int(input("구구단 입력: "))
while count <= 9:
  print(num, " * ", count, " = ", (num * count))
  count += 1

#2 16, 반복될떄마다 n*2가 실행됨, 2 -> 4 -> 8 -> 16

#3
count = 0
correct_pwd = "1234"
while True:
  user_pwd = input("비밀번호 입력 : ")
  if user_pwd == correct_pwd:
    print("로그인 성공")
    break
  else:
    count = count + 1
    print("남은 기회: ", count, "번")

  if count == 3:
    print("계정이 잠겼습니다.")
    break

#4
import random

num = random.randint(1, 100)
count = 0
while True:
  result = int(input("입력 : "))
  count += 1 
  if num > result:
    print("업")
  elif num < result:
    print("다운")
  elif num == result:
    print("정답!", count, "번 만에 맞혔어요")
    break

#5
count = 1
while count <= 5:
  print(count)
  count += 1        #count 숫자가 계속 1이라서 무한 반복임