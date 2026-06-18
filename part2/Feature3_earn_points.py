from utils import find_card

def earn_points():

    card_id = input(
        "Nhập mã thẻ: "
    ).strip()

    card = find_card(card_id)

    if not card:

        print("Không tìm thấy!")

        return

    bill = int(
        input(
            "Nhập tổng tiền: "
        )
    )

    earned, promoted = card.earn_points(bill)

    print(f"Được tích {earned} điểm")

    print(
        f"Tổng điểm: {card.points}"
    )

    if promoted:

        print(
            "Chúc mừng!"
        )

        print(
            "Khách hàng đã lên VIP"
        )

    print(
        f"Hạng: {card.tier}"
    )