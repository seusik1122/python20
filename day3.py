#1번
num = int(input("숫자 입력 : "))
if num % 2 == 0:
  print("짝수입니다")
else:
  print("홀수입니다")

#2번. "10"은 str이고 10은 int라 type이 달라서
print(10 > 5)           #True
print(10 == 10.0)       #True
print("10" == 10)       #False
print(7 != 7)           #False
print(5 > 3 and 2 > 4)  #False
print(5 > 3 or 2 > 4)   #True

#3번
age = int(input("나이 입력 : "))
if age > 18:
  print("입장 가능")
else:
  print("입장불가")

#4번
correct_id = "kim"
correct_pw = "1234"

id = input("id 입력 : ")
pw = input("비번 입력 : ")
if id == correct_id and pw == correct_pw:
  print("로그인 성공")
else:
  print("로그인 실패")

#5번 age 변수 타입이 str이라 오류가 남(이름은 그냥 넘겨)
age = 20
if int(age) >= 19:
  print("성인")