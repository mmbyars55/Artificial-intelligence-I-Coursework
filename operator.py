
# =========================================
#  Created by: Kenny Davila Castellanos
#      For: CSC 480 - AI 1
#
#  Modified by: Matt Byars
#  Modified When: 9/16/2026
# =========================================


from .operator_tree_element import OperatorTreeElement
from .operand import Operand

class Operator(OperatorTreeElement):
    def __init__(self, value, children):
        super().__init__(value)
        # this is a "private" attribute of the class
        self.__children = children

    def evaluate(self):
        # Overrides the evaluate function from parent class.
        if self.get_value() == "+":
            return self.__children[0].evaluate()+ self.__children[1].evaluate()
        elif self.get_value()=="-":
            return self.__children[0].evaluate()-self.__children[1].evaluate()
        elif self.get_value() == "*":
            return self.__children[0].evaluate()*self.__children[1].evaluate()
        elif self.get_value() == "/":
            return self.__children[0].evaluate()/self.__children[1].evaluate()
        else:
            raise ValueError("Unknown operator: " + self.get_value());
        # TODO: apply the local operator and return the value
        #       - self._value == "+" ?
        #       - self._value == "*" ?
        #       - self._value == "-" ?
        #       - self._value == "/" ?
        raise NotImplementedError()

    def post_order_list(self, out_list):
        # Overrides the post_order_list function from parent class.
        # TODO: Should add itself and its children ... all in post-order
        # hint: recursion is needed
        self.__children[0].post_order_list(out_list);
        self.__children[1].post_order_list(out_list);
        out_list.append(self);

    @staticmethod
    def BuildFromJSON(json_data):
        # Overrides the BuildFromJSON function from parent class.
        if json_data["operands"][0]["type"]=="operator":
            x=Operator.BuildFromJSON(json_data["operands"][0])
        else:
            x=Operand.BuildFromJSON(json_data["operands"][0])

        if json_data["operands"][1]["type"]=="operator":
            y=Operator.BuildFromJSON(json_data["operands"][1])
        else:
            y=Operand.BuildFromJSON(json_data["operands"][1])

        return Operator(json_data["value"], [x,y]);

        # TODO: Use  JSON data is used to create and return a valid Operator object
        #       which in turn requires recursively creating its children.
        #
        #  This function assumes that json_data contains the info for an Operator Node
        #     and all of its children, and children of its children, etc.

        raise NotImplementedError()

