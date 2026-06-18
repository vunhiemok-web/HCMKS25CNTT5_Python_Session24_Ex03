from main import cards_database
from MemberCard import MemberCard
from utils import find_card

def register_card():

    card_id = input("Nhập mã thẻ: ").strip()

    if not MemberCard.is_valid_card_id(card_id):

        print("Mã thẻ không hợp lệ!")

        return

    if find_card(card_id):

        print("Mã thẻ đã tồn tại!")

        return

    name = input(
        "Nhập tên khách hàng: "
    ).strip()

    card = MemberCard(card_id, name)

    cards_database.append(card)

    print("Đăng ký thành công!")