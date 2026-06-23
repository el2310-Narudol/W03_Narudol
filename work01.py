#if -else
try:
    a = float(input("กรุณากรอกตัวเลข : "))

    if a>10:    
        print("มากกว่า 10")
    elif a<0:
        print("ติดลบ")
    elif a==10:
        print("เท่ากับ 10")
    else:
        print("อยู่ระหว่าง 0-9")
except ValueError:
    print("กรุณากรอกตัวเลขเท่านั้น")
    raise
