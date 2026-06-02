# (1) Phân tích lỗi
# Hãy trả lời các câu hỏi sau:

# Sau khi chạy dòng lệnh dưới đây, danh sách express_orders thay đổi như thế nào?
# express_orders.insert(0, "GE100-FAST")
# Danh sáhc express_orders sẽ đẩy các đơn hàng truớc đó về phía sau và chèn đơn "GE100-FAST" vào đầu mảng để phục vụ đơn hỏa tốc

# Vì sao dòng sau sửa nhầm đơn hàng "GE101" thay vì sửa "GE102-WRONG"?
# express_orders[1] = "GE102-UPDATED"
# Lý do sửa nhầm là do trước khi update thì đã có câu lệnh thêm vào đầu mảng cho đơn hỏa tốc làm thay đổi vị trí của các đơn hàng, khiến cho
# hệ thống sửa nhầm đơn ở vị trí index = 1 là "GE101" thay vì sửa đơn "GE102-WRONG" ở index = 2

# Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" đang nằm ở index nào?
# Đơn hàng "GE102_WRONG" đang ở index = 2

# Vì sao dòng sau không xóa đúng đơn hàng bị hủy?
# express_orders.pop(3)
# Nếu xét theo thứ tự code sai hiện tại thì nó vẫn xóa đúng em nghĩ đề này bị sai mong người chấm điểm xem xét lại đề. Theo quan điểm của em
# dòng này vẫn chạy đúng

# Nếu muốn xóa đúng đơn hàng "GE103-CANCEL", nên dùng remove() như thế nào?
# Nếu muốn xóa đúng đơn hàng "GE103-CANCEL" thì dùng express_orders.remove("GE103-CANCEL")

# Phương thức pop() không truyền index sẽ lấy phần tử ở đâu trong danh sách?
# Nếu không truyền tham số phương thức pop sẽ lấy phần tử ở cuối danh sách tương đương với index = -1

# Vì sao dòng sau lấy sai đơn hàng đang giao?
# current_order = express_orders.pop()
# Bởi vì pop không truyền tham số sẽ lấy cuối mảng chứ không phải lấy đầu mảng chính vì thế hành vi này tạo ra kết quả sai

# Muốn lấy đơn hàng đầu tiên trong danh sách ra để giao, cần viết lệnh như thế nào?
# current_order = express_orders.pop(0)

# Muốn chương trình cho ra kết quả đúng, cần sửa lại những dòng nào?
# Phải sửa dòng:
# - Sửa mã đơn hàng: express_orders[2] = "GE102-UPDATED"
# - Sửa đơn hàng đầu tiên bắt đầu giao: current_order = express_orders.pop(0)

# (2) Sửa lỗi
# Viết lại source code đúng chuẩn.
#
# Đảm bảo hệ thống chuẩn hóa chính xác theo yêu cầu:
#
# Danh sách đơn hàng còn lại: ['GE101', 'GE102-UPDATED', 'GE104']
# Đơn hàng đang giao: GE100-FAST

# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.pop(3)

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)
