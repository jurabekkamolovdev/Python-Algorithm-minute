#1 chi vektorni qabu qilish
vector1 = list(map(float, input().split()))

#2 chi vektorni qabu qilish
vector2 = list(map(float, input().split()))

# 2 ta vektorni qo'shish
scalar_product = vector1[0] * vector2[0] + vector1[1] * vector2[1] + vector1[2] * vector2[2]

# natijani chiqaish
print(scalar_product)
