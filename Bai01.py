
""" 
    PHÂN TÍCH LỖI: 
    do Trace luồng xử lý  khi gọi /getStudents 
    khi mở file thì nó sẽ chỉ lấy path  "/" đầu tiên 
    mà mình đang get với path "/getStudents" nên khhoogn ra được 
    và lỗi không tìm thấy 404 
    FastAPI không nên trả về String vì khi có decoration
    thì nên trả về dictionary
    
    Sửa code
"""
from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/students")
def get_students():
    return {
        "Danh sach sinh vien ": students
    }