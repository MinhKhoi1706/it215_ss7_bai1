# Test case 1

# Dữ liệu gửi lên: order_id = 999

# Kết quả hiện tại: HTTP 200 OK

# {
#     "message": "Order not found"
# }

# Kết quả đúng mong muốn: HTTP 404 Not Found

# {
#     "detail": "Order not found"
# }

# Lỗi phát hiện: Không trả đúng mã trạng thái HTTP khi không tìm thấy đơn hàng.

# Test case 2

# Dữ liệu gửi lên: order_id = 1

# Kết quả hiện tại: HTTP 200 OK

# {
#     "id": 1,
#     "customer_name": "Nguyen Van A",
#     "total_amount": 1500000.0,
#     "profit_margin": 0.25,
#     "supplier_id": "SUP_DELL_01"
# }

# Kết quả đúng mong muốn: HTTP 200 OK

# {
#     "id": 1,
#     "customer_name": "Nguyen Van A",
#     "total_amount": 1500000.0
# }

# Lỗi phát hiện: API làm lộ thông tin.

from fastapi import FastAPI, HTTPException, status

app = FastAPI()

orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,
        "supplier_id": "SUP_DELL_01"
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,
        "supplier_id": "SUP_LOGI_02"
    }
]

@app.get("/orders/{order_id}", status_code=status.HTTP_200_OK)
def get_order_detail(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return {
                "id": order["id"],
                "customer_name": order["customer_name"],
                "total_amount": order["total_amount"]
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Order not found"
    )

