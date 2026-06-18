#  PHÂN TÍCH THIẾT KẾ (Code Review & Architecture)
# 1. Tại sao point_value_vnd là Class Attribute thay vì Instance Attribute?

# Đây là quy tắc kinh doanh chung của toàn hệ thống (1 điểm = X VNĐ), áp dụng đồng thời cho tất cả thẻ thành viên.
# Nếu khai báo trong __init__ (self.point_value_vnd = 1000):
# Mỗi đối tượng sẽ có bản sao riêng → khi cập nhật tỷ giá qua @classmethod (Chức năng 5), chỉ có đối tượng được gọi mới thay đổi, các thẻ khác vẫn giữ giá trị cũ → không đồng bộ, vi phạm yêu cầu nghiệp vụ.
# Tiêu tốn bộ nhớ vô ích vì dữ liệu giống nhau.

# Lợi ích của Class Attribute: Chỉ có một bản duy nhất trong bộ nhớ, tất cả instance đều truy cập được, và @classmethod có thể thay đổi dễ dàng.

# 2. Tại sao is_valid_card_id nên dùng @staticmethod?

# Phương thức này không phụ thuộc vào trạng thái của instance hay class (không dùng self hay cls).
# Nó chỉ thực hiện kiểm tra định dạng chuỗi thuần túy.
# Không bắt buộc phải tạo object trước khi kiểm tra → giúp phát hiện lỗi sớm, tránh khởi tạo đối tượng vô ích khi mã thẻ không hợp lệ.

# 3. Tính Encapsulation qua Name Mangling (__points, __tier)

# Ngăn chặn truy cập trực tiếp từ bên ngoài: card.__points = 999999 (gian lận điểm).
# Buộc tất cả thay đổi điểm phải đi qua hai phương thức nghiệp vụ duy nhất: earn_points() và redeem_points() → đảm bảo logic kinh doanh (tích điểm, thăng hạng, kiểm tra hợp lệ) luôn được thực thi.
# Bảo vệ tính toàn vẹn dữ liệu, tránh lỗi logic và gian lận từ code bên ngoài.