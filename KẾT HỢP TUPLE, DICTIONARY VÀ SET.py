# BÀI TẬP CODE: KẾT HỢP TUPLE, DICTIONARY VÀ SET

# 1. TẠO TUPLE HẰNG SỐ:
STATUSES = ("Active", "Pending", "Suspended")

# Khởi tạo Set ban đầu (lưu ý: Set tự động loại bỏ giá trị 'python' trùng lặp)
initial_tags = {"python", "beginner", "udemy", "python"}

# 2. TẠO DICTIONARY HỒ SƠ:
user_data = {
    "user_id" : 1005,
    "username" : "student_A",
    # Gán phần tử thứ hai của Tuple STATUSES
    "status" : STATUSES[1],
    # Gán Set vào Dictionary
    "tags" : initial_tags
}

# 3. THAO TÁC SET:
# Thêm thẻ mới trực tiếp vào Set được lưu trong Dictionary
user_data["tags"].add("coding")


# 4. TRUY CẬP LỒNG NHAU VÀ IN:
# Truy cập Trạng thái
user_status = user_data["status"]
# Truy cập Set Tags đã được cập nhật
user_tags = user_data["tags"]


print("--- KẾT QUẢ BÀI TẬP ---")
print(f"1. Trạng thái người dùng (Truy cập qua Dictionary): {user_status}")
print(f"2. Tất cả Tags (Sau khi thêm 'coding'): {user_tags}")

# In ra toàn bộ Dictionary để kiểm tra:
print(f"3. Dictionary hoàn chỉnh: {user_data}")