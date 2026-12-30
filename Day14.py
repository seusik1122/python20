#1
while True:
  try:
    age = int(input("나이 입력 : "))
    break
  except ValueError:
    print("숫자만 입력하시오")
print(f"입력한 나이 : {age}")

#2 
#5
#0으로 나눌 수 없어요

#3
def get_number(message):
  try:
    num = int(input(message))
    return num
  except ValueError:
    print("숫자를 입력하시오")

price = get_number("가격: ")
print(price)

#4
def get_number(message1, message2):
  while True:
    try:
      num1 = int(input(message1))
      num2 = int(input(message2))
      op = input("연산자 선택(+, -, *, /)")
      if op == "+":
        return num1 + num2
      elif op == "-":
        return num1 - num2
      elif op == "*":
        return num1 * num2
      elif op == "/":
        return num1 / num2
      else:
        print("지원하지 않는 연산자입니다")
    except ZeroDivisionError:
      print("0으로 나눌수 없어요")

#5
while True:
  try:
    age = int(input("나이: ")) 
    break                           #break가 없었음
  except ValueError: 
    print("숫자를 입력하세요")
print(f"내년 나이: {age + 1}")