#1
score = [1,2,3,4,5]
print(score[0])
print(score[4])
print(len(score))

#2 배, 딸기, [배, 귤], 5 

#3
basket = []
while True:
  shop = input("상품 이름 : ")
  if shop == "q":
    break
  basket.append(shop)

print("상품목록 : ",basket, "상품갯수 : ", len(basket))

#4
names = ["지훈", "정훈", "수정", "영훈", "호정"]

name_delete = input("삭제할 이름을 입력하시오 : ")

if name_delete in names:
    names.remove(name_delete)
    print(name_delete, "삭제완료")
    print("남은 명단 :", names)
else:
    print("명단에 없습니다")

#5
nums = [10, 20, 30]
print(nums[2])  #0부터 시작해서 2까지 존재해서 3은 없음