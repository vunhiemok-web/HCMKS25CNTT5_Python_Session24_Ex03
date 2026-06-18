def find_card(card_id, cards_database):

    for card in cards_database:

        if card.card_id == card_id:
            return card

    return None