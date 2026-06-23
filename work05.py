# การลบข้อมูลใน List
friut = ["apple", "banana", "orange", "grape", "kiwi"]

# ลบตามที่ต้องการ
#friut.remove("banana")
#print(friut)

# ลบตามตำแหน่ง
delete_friut = friut.pop(2)
print(friut)

del friut[1]
print(friut)

friut.clear()
print(friut)