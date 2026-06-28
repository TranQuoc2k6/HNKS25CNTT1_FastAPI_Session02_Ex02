"""
    * Phân tích lỗi:
    1. Endpoint hiện tại trong source code là gì?
        - endpoint hiện tại là student
    2. Vì sao khi gọi GET /students lại bị lỗi 404 Not Found?
        - vì sai lệch đường dẫn. Định nghĩa endpoint là students nhưng gọi lại là students
    3.Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên?
        - Danh sách là gồm nhiều sinh viên --> để student là số ít >> KHÔNG HỢP LỆ
    4.Vì sao dòng return students[0] chưa đúng với yêu cầu nghiệp vụ?
        - Nghiệp vụ yêu cầu phải trả về toàn bộ sinh viên nhưng student[0] thì chỉ trả về một sinh viên và là sinh viên đầu tiên
    5. API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?
        - /students >> ĐÚNG
"""

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_student():
    return students