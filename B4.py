# Input: Lấy số chi nhánh và số học viên từng lớp từ người dùng
# Output: In ra thông báo
#   - Sĩ số trên 20 học viên -> Lớp học ổn định
#   - Sĩ số dưới 20 học viên -> Lớp cần được nhắc nhở, theo dõi
#   - 0 học viên đi học -> Lớp vắng toàn bộ, bỏ qua đánh giá trạng thái
#
# Bảng dữ liệu         | Kiểu dữ liệu 
# Số chi nhánh         | int          
# Số học viên từng lớp | int          
#
# Luồng dữ liệu:
#   - Đầu tiên, cho người dùng nhập số chi nhánh. Mặc định mỗi chi
# chi nhánh sẽ có 2 lớp học, khi nhập số học viên từng lớp, nếu số 
# học viên nhỏ hơn 0 -> [LỖI] và bắt người dùng nhập lại. Nếu số 
# học viên bằng 0 -> Lớp vắng toàn bộ và không đưa lời nhận xét.
# Khi nhập số học viên nhỏ hơn 20 -> [NHẮC NHỞ]
# Khi nhập số học viên lơn hơn hoặc bằng 20 -> [LỚP HỌC ỔN ĐỊNH]

branch = int(input("Hãy nhập số chi nhánh: "))

if branch == 0:
    print("Kết thúc chương trình!")
    exit()
    
text = ""
for i in range(1, branch + 1):
    print(f"Chi nhánh {i}:\n")
    for j in range(1, 3):
        number_of_students = int(input(f"Nhập số học viên đi học của lớp {j}: "))

        while number_of_students < 0:
            number_of_students = int(input("Số học viên không hợp lệ. Vui lòng nhập lại: "))
                
        if number_of_students == 0:
            text = "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái"
        elif number_of_students < 20:
            text = "Lớp cần được nhắc nhở theo dõi"
        elif number_of_students >= 20:
            text = "Lớp học ổn định"
            
        print(f"Chi nhánh {i} - Lớp {j}: {text}")
            
                