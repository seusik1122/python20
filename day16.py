#C1
"""
  15000
  잔액부족
  출금완료
  12000
"""

#C2
class Product:
  def __init__(self, name, price):
    self.name = name
    self.price = price

  def total(self, count):
    return self.price * count

coffee = Product("아메리카노", 4500)
print(f"{coffee.name} : {coffee.total(3)}원")

#R1
sale_price = 30000
sale_percent = 0.2

def get_sale_price(price):
  if price >= sale_price:
    return price - (price * sale_percent)
  return price

print(get_sale_price(25000))
print(get_sale_price(40000))

#R2
import json

filename = "todos.json"
todos = []

def load_json(filename):
  try:
    with open(filename, "r", encoding="utf-8") as f:
      todos = json.load(f)
      return todos
  except FileNotFoundError:
    return []

def save_json(todos, filename):
  with open(filename, "w", encoding="utf-8") as f:
    json.dump(todos, f, ensure_ascii=False, indent=2)

todos = load_json(filename)
print(f"현재 할일 개수 : {len(todos)}개")

while True:
  todo = input("할일 추가(없으면 q) : ")
  if todo == "q":
    break
  todos.append(todo)

save_json(todos, filename)

#R3
N = int(input("1부터 자유롭게 숫자를 적으시오 : "))
count =0

for i in range(1, N+1):
  if i % 2 == 0:
    count += 1

print(f"결과 : {count}")