class MemberCard:

    point_value_vnd = 1000

    def __init__(self, card_id, name):

        self.card_id = card_id
        self.name = name.title()

        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):

        if len(card_id) != 4:
            return False

        if not card_id.startswith("RC"):
            return False

        if not card_id[2:].isdigit():
            return False

        return True

    def earn_points(self, bill_amount):

        earned = bill_amount // 10000

        old_tier = self.__tier

        self.__points += earned

        if self.__points >= 100:
            self.__tier = "VIP"

        promoted = old_tier != self.__tier

        return earned, promoted

    def redeem_points(self, points_to_use):

        if points_to_use <= 0:
            return False, 0

        if points_to_use > self.__points:
            return False, 0

        self.__points -= points_to_use

        discount = (
            points_to_use *
            MemberCard.point_value_vnd
        )

        return True, discount

    @classmethod
    def update_point_value(cls, new_value):

        if new_value > 0:

            cls.point_value_vnd = new_value

            return True

        return False