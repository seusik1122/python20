#1번
age = input("태어난 연도 : ")

print("올해 나이 : ", 2026 - int(age))

#2번. 예측 35
a = input("첫 번째 수: ")
b = input("두 번째 수: ")
print(int(a) + int(b))

#3번. 
m = input("키(m) : ")
kg = input("체중(kg) : ")
bmi = int(kg) / (float(m) ** 2)
print("bmi : " , bmi)

#4번. 1. int / 2. floot / 3. str / 4. bool

#5번. abc는 글자로 int(정수)로 바꿀수 없어. 어제는 변수 문제였지만 지금은 str인 abc를 int로 바꾼게 문제
num = int("abc")