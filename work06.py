# เรียงลำดับ
score = [10, 20, 15, 30, 25,54, 5,40, 35, 45,93,50, 60, 55, 70, 65, 80,80,80, 75, 90, 85]
score_copy = score.copy()
print(score)
print(score_copy)
score_copy.sort(reverse=False)
print(score_copy)

if 30 in score_copy:
    position = score_copy.index(30)
    print(score_copy)
    print("ตำแหน่งอยู่ที่ index = ",position)

# การนับจำนวนซ้ำ
count_80 = score_copy.count(80)
print("จำนวนที่ซ้ำกันของ 80 คือ ",count_80)


number = [1, 2, 3, 4, 5]
num_copy = number.copy()
num_reverse = number.copy()
number.sort()
print(number)