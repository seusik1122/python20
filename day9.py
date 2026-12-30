#1
words = {"apple": "사과", "book": "책", "cat": "고양이"}

print(words["apple"])
words["boy"] = "소년"

for word, meaning in words.items(): 
    print(word, ":", meaning)

#2 {'사과': 3, '배': 3, '귤': 10} / 3 / True False

#3
words = {"apple": "사과", "book": "책", "cat": "고양이"}

while True:
    answer = input("단어 입력 (종료: q) : ")
    if words.get(answer):
       print(answer, "있습니다")
    elif answer == "q":
       break
    else:
        print("없는 단어입니다")

#4
menu = {"아메리카노": 4500, "라떼": 5000, "에이드": 5500, "스무디": 6000}

for menus, won in menu.items():
    print(menus, ": ", won)

max = 0

for menus, won in menu.items():
    if won > max:
        max = won

print("")

#5
ages = {"kim": 25, "lee": 30}
ages["park"] = 30
print(ages["park"])   #원래는 park이라는 키가 없어서 작동을 못함