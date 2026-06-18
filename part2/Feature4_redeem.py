from utils import find_card

def redeem():

    card_id = input(
        "Nhập mã thẻ: "
    ).strip()

    card = find_card(card_id)

    if not card:

        print("Không tìm thấy!")

        return

    point = int(
        input(
            "Nhập số điểm: "
        )
    )

    success, discount = (
        card.redeem_points(point)
    )

    if success:

        print(
            f"Đã trừ {point} điểm."
        )

        print(
            f"Giảm giá "
            f"{discount:,} VNĐ"
        )

        print(
            f"Còn lại: "
            f"{card.points}"
        )

    else:

        print(
            "Không thể đổi điểm!"
        )

        print(
            f"Điểm hiện tại: "
            f"{card.points}"
        )