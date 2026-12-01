def info(**detail):
    print("ชื่อ:", detail["fname"])
    print("นามสกุล:", detail["lname"])
    print("ชื่อเล่น:", detail["nickname"])
    print("เบอร์โทร:", detail["phone"])
    print("วันเดือนปีเกิด:", detail["date"])

    info(fname="Chutikan",lname="malam",nickname="Tam",phone="0653028250",date="30/01/52")

