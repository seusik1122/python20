#1
import json

words = {"apple" : "사과", "human" : "사람", "air" : "공기"}
filename = "words.json"

with open(filename, "w", encoding="utf-8") as f:
  json.dump(words, f, ensure_ascii=False, indent=2)

"""
정답 : 
{
  "apple": "사과",
  "human": "사람",
  "air": "공기"
}
"""

#2
with open(filename, "r", encoding="utf-8") as f:
  words = json.load(f)
for key, value in words.items():
  if key == "apple":
    print(f"{key} : {value}")

#3 [80, 90, 100] [80, 90]

#4
def load_words(filename):
  try:
    with open(filename, "r", encoding="utf-8") as f:
      words = json.load(f)
      return words
  except FileNotFoundError:
    return {}

def save_words(words, filename):
  with open(filename, "w", encoding="utf-8") as f:
    json.dump(words, f, ensure_ascii=False, indent=2)

print(load_words("없는파일.json"))

#5
import json

all_words = {}

def load_words(filename):
  try:
    with open(filename, "r", encoding="utf-8") as f:
      words = json.load(f)
      return words
  except FileNotFoundError:
    return {}

def save_words(words, filename):
  with open(filename, "w", encoding="utf-8") as f:
    json.dump(words, f, ensure_ascii=False, indent=2)

print(load_words("day15_number5.json"))

while True:
  word = input("단어 입력 : ")
  if word == "q":
    break
  else:
    korea_word = input("뜻 입력 : ") 
    all_words[word] = korea_word

save_words(all_words, "day15_number5.json")