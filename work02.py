#String Methods
call_sign = "   Bravo  "
massage = "   EMERGENCY RADIO   "

# การจัดการ White space
clean_call_sign = call_sign.strip()
print(clean_call_sign)

# การเปลี่ยนตัวพิมพ์
upper_call_sign = call_sign.upper()
lower_massage = massage.lower()
print(upper_call_sign)
print(lower_massage)

# การตรวจสอบข้อความ
if "emergency" in lower_massage:
    print("มีข้อความอยู่")
else:
    print("ไม่มีข้อความอยู่")