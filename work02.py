# SET
music_club ={"Dung","Hana","Oinoa"}
color = {"Red","Green","Blue","Orange"}
friut = {"Apple","Banana","Mango","Orange"}
# print("รายชื่อ : " ,music_club)
# print(f"รายชื่อสมาชิก : {music_club}")
print(f"รวมเซท {music_club} {color} {friut}") 

# union = รวมสมาชิกทั้งหมด (|)
print(f"รวมสมาชิกทั้งหมด : {music_club | color | friut}") 
all_member = music_club | color | friut
print(f"รวมสมาชิกทั้งหมด : {all_member}")

# Intersection = สมาชิกที่ซ้ำกัน (&)
color_friut = color & friut
print(f"สมาชิกที่ซ้ำกัน : {color_friut}")
print(f"สมาชิกที่ซ้ำกัน : {music_club & color & friut}") #ไม่ซ้ำกันเลยก็จะไม่แสดงอะไร

# Difference = สมาชิกที่ไม่ซ้ำกัน (-)
dif_color_friut = color - friut
print(f"สมาชิกที่ไม่ซ้ำกัน : {dif_color_friut}")
dif_friut_color = friut - color
print(f"สมาชิกที่ไม่ซ้ำกัน : {dif_friut_color}")

# Symmetric Difference = สมาชิกที่ไม่ซ้ำกันทั้งสองฝั่งหรืออยู่กลุ่มใดกลุ่มหนึ่ง (^)
sym_color_friut = color ^ friut
print(f"รายชื่อ : {sym_color_friut}")

# การตรวจสอบสมาชิกอยู่ใน set หรือไม่?
set_check = {"orange","banana"}
if set_check.issubset(friut):
    print("มี")
else:
    print("ไม่มี")
    