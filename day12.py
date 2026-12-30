#1
cart = []
free_shipping_line = 15000
shipping_fee = 3000

def add_item(cart, name, price, count):
  cart.append({"name": name, "price": price, "count": count})

def get_subtotal(cart):
  subtotal = 0
  for cart in cart:
    subtotal += cart["price"] * cart["count"]
  return subtotal

def get_total(subtotal):
  if subtotal >= free_shipping_line:
    return subtotal
  else:
    return subtotal + shipping_fee

while True:
  shop_name = input("상품 이름(q누를시 종료) : ")
  if shop_name == "q":
    break
  else:
    shop_price = int(input("상품 가격 : "))
    shop_count = int(input("상품 갯수 : "))
    add_item(cart, shop_name, shop_price, shop_count)

print(get_total(get_subtotal(cart)))

#2 7 8

#3 
words = []

def add_word(words, word, meaning):
  words.append({"word" : word, "meaning" : meaning})

def find_word(words, word):
  for words in words:
    if word == words["word"]:
      print(words["meaning"])
      return
  
  print("없는단어입니다")

while True:
  word_name = input("영단어 이름(q누를시 종료) : ")
  if word_name == "q":
    break
  else:
    word_meaning = input("영어 뜻 : ")
    add_word(words, word_name, word_meaning)

while True:
  find_english_word = input("찾는 영단어(q누를시 종료) : ")
  if find_english_word == "q":
    break
  else:
    find_word(words, find_english_word)

#4 
import random

def check_guess(guess, answer):
  if guess > answer:
    print("다운!")
  elif guess < answer:
    print("업!")
  elif guess == answer:
    print("정답!")

num_answer = random.randint(1, 100)

while True:
  num_guess = int(input("숫자 입력 : "))
  check_guess(num_guess, num_answer)
  if num_guess == num_answer:
    break

#5
def make_total(prices):
    total = 0
    for price in prices:
        total += price
    return total           # return이 없었음

real_total = make_total([1000, 2000, 3000])
print(real_total)