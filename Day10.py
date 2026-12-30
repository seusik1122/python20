#1
students = [
    {"name": "kim", "score": 85},
    {"name": "lee", "score": 92},
    {"name": "park", "score": 78},
]
for student in students:
  print(student["name"], ":", student["score"])

#2
new_name = input("이름 : ")
new_score = int(input("점수 : "))

students.append({"name" : new_name, "score" : new_score})

for name in students["name"]:
  print(name, end=" ")

scores = []
for student in students:
  scores.append(student["score"])

average = sum(scores) / len(students)
print("평균 : ", average)

#T1
cart = [
    {"name": "우유", "price": 2500, "count": 2},
    {"name": "빵", "price": 3000, "count": 1},
    {"name": "계란", "price": 6000, "count": 1},
]

each_price = []
for carts in cart:
  each_price.append(carts["price"] * carts["count"])

final_price = sum(each_price)

if final_price >= 15000:
  print(final_price, " 무료 배송입니다.")
elif final_price < 15000:
  print(final_price + 3000, " 3000원 추가입니다.")

#T2. 5 3

#T3.
names = ["지훈", "정훈", "수정", "영훈"]
name_check = []

while True:
  name = input("출석 이름 적기 : ")

  if name == "q": break
  elif name not in name:
      print("명단에 없는 이름입니다.")
  elif name in name_check:
    print("이미 출석했습니다")
  elif name not in name_check:
    name_check.append(name)
    name.remove(name)
    print("출석확인")

print("출석자 :", *name_check)
print("결석자 :", *names)

#T4

scores = {"kim": 80, "lee": 95}
for name in scores:
    if scores[name] >= 90:          # :가 없음
        print(name, "우수")
avg = sum(scores.values()) / len(scores)     # values가 없음
print(avg)