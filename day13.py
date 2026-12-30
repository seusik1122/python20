#1
name = "아메리카노"
price = 4500
count = 3
print(f"kim님, {name} {count}잔 총 {price * count:,}원 입니다.") 

#2
# Hello, Python
# hello,python
# ["사과", "귤", "배"]
# 3
# False

#3
def clean_input(text):
  return text.strip().lower()

print(clean_input("  Q  "))
print(clean_input("Apple "))

#4
def get_average_from_text(text):
  num = text.split(",")
  plus = 0
  for i in num:
    plus += float(i)
  return plus / len(num)

result = get_average_from_text("85,92,78,64")
print(f"평균 : {result}점")

#5
nums = "10 20 30".split()              #str로 저장됨
print(int(nums[0]) + int(nums[1]))