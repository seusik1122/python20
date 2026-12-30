#1
def greet(name):
  print("안녕하세요!", name, "님!")

greet("kim")
greet("lee")

#2 5 / 5 None

#3
deliver = 15000

def get_total(subtotal):
  if deliver <= subtotal:
    return subtotal
  else:
    return subtotal + 3000

print(get_total(14000))
print(get_total(20000))

#4
class_a = [85, 92, 78]
class_b = [60, 70, 80, 90]

def get_average(scores):
  result = 0
  for i in scores:
    result = result + i
  return result

print(get_average(class_a))
print(get_average(class_b))

#5
def square(n):
    return n * n   # result 대신 return
  
print(square(4))