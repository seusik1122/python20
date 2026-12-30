#1
score = int(input("점수 : "))
A = 90
B = 80
C = 70
D = 60
if score >= A:
    print("A")
elif score >= B:
    print("B")
elif score >= C:
    print("C")
elif score >= D:
    print("D")
else:
    print("F")

#2 에측 D, 첫 if에서 60보다 커서 D로 출력
score = 95
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")

#3
age = int(input("나이 : "))
if age >= 65 or age < 8:
    print("무료")
elif 19 >= age >= 8:
    print("5000원")
elif 64 >= age >= 20:
    print("10000원")

#4
correct_id = "kim"
correct_pw = "1234"

user_id = input("아이디 : ")
user_pw = input("비번 : ")

if correct_id == user_id:
    if correct_pw == user_pw:
        print("로그인 성공")
    else:
        print("비밀번호가 틀렸습니다")
else:
    print("없는 아이디 입니다.")

#5 1. =이 아니라 ==입니다. 이유는 =은 변수에 대입하는것 입니다. / 2. if 맨 뒤에 : 이게 없습니다.
score = 85
if score == 85:
    print("85점입니다")