# Dictionary
phone_book = {}
phone_book2 = dict()

# สร้างค่าใน Dict
student = {
    "name": "Narudol",
    "gender": "Man",
    "age": 25,
    "number": 10,
    "tel": "092-441-3232"
}

#print(student["name"])
#print(student["gender"])
print(student["age"])
#print(student["number"])
#print(student["tel"])

#การเปลี่ยนค่าใน Dict
student["age"] = 26
print(student["age"])

# การลบค่าใน Dict
del student["age" ]
removed_value = student.pop("age", "ไม่มีข้อมูล")
print(removed_value) # จะแสดงค่าที่ถูกลบ

# ส่วนใหญ่จะใช้แบบนี้ในการใช้งานจริงเพื่อป้องกัน error กรณีที่ไม่มี key นั้นๆ
#name_student = student.get("name","ไม่มีข้อมูล")
#print(name_student)

# room_number, capacity, equipment, teacher
class_room = {
    "room_number": "R302",
    "capacity": 30,
    "equipment": ["Projector", "Whiteboard", "Computer"],
    "teacher": { #dictionary ซ้อน dictionary
        "name": "Dr.Somchai Ruckchart",
        "subject": "Programming",
        "tel": "089-123-4567"
    }
}
print(class_room)