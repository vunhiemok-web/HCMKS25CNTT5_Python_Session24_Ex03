from main import cards_database

def display_cards():

    if not cards_database:

        print("Danh sách trống!")

        return

    for index, card in enumerate(cards_database, start=1):

        print(
            f"{index}. "
            f"Mã: {card.card_id} | "
            f"Tên: {card.name:<20} | "
            f"Điểm: {card.points:<3} | "
            f"Hạng: {card.tier}"
        )