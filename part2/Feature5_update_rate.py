from MemberCard import MemberCard

def update_rate():

    print(
        f"Tỷ giá hiện tại:"
    )

    print(
        f"1 điểm = "
        f"{MemberCard.point_value_vnd:,} VNĐ"
    )

    new_rate = int(
        input(
            "Nhập tỷ giá mới: "
        )
    )

    MemberCard.update_point_value(
        new_rate
    )

    print("Cập nhật thành công!")

    print(
        f"1 điểm = "
        f"{MemberCard.point_value_vnd:,} VNĐ"
    )