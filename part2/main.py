from MemberCard import MemberCard
from Feature1_displaycard import display_cards
from Feature2_register_card import register_card
from Feature3_earn_points import earn_points
from Feature4_redeem import redeem
from Feature5_update_rate import update_rate


cards_database = []

card1 = MemberCard("RC01", "Nguyen Van A")
card1._MemberCard__points = 150
card1._MemberCard__tier = "VIP"

card2 = MemberCard("RC02", "Tran Thi B")
card2._MemberCard__points = 20

cards_database.extend([card1, card2])

while True:

    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN =====")

    print("1. Xem danh sách")

    print("2. Đăng ký thẻ")

    print("3. Tích điểm")

    print("4. Đổi điểm")

    print("5. Cập nhật tỷ giá")

    print("6. Thoát")

    choice = input(
        "Chọn chức năng: "
    )

    if choice == "1":

        display_cards()

    elif choice == "2":

        register_card()

    elif choice == "3":

        earn_points()

    elif choice == "4":

        redeem()

    elif choice == "5":

        update_rate()

    elif choice == "6":

        print(
            "Cảm ơn bạn đã sử dụng!"
        )

        break

    else:

        print(
            "Lựa chọn không hợp lệ!"
        )