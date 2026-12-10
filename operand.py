
# =========================================
#  Created by: Kenny Davila Castellanos
#      For: CSC 480 - AI 1
#
#  Modified by: Matt Byars
#  Modified When: 9/16/2026
# =========================================


from .operator_tree_element import OperatorTreeElement


class Operand(OperatorTreeElement):
    def __init__(self, value):
        super().__init__(value)

    def evaluate(self):
        return self.get_value();

    def post_order_list(self, out_list):
        # Overrides the post_order_list function from parent class.
        out_list.append(self);

    @staticmethod
    def BuildFromJSON(json_data):
        # Overrides the BuildFromJSON function from parent class.
        return Operand(json_data["value"])

