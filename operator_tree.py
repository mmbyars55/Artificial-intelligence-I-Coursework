
# =========================================
#  Created by: Kenny Davila Castellanos
#      For: CSC 480 - AI 1
#
#  Modified by: Matt Byars
#  Modified When: 9/16/2026
# =========================================

from .operand import Operand
from .operator import Operator
class OperatorTree:
    def __init__(self, root):
        # this is a "private" attribute of the class
        self.__root = root

    def evaluate(self):
        # TODO: evaluate the expression .. starting from the root
        return self.__root.evaluate()

    def post_order_list(self):
        # TODO: create a post-order traversal .. starting from the root
        # HINT: you will need a list to put the results.
        list=[]
        self.__root.post_order_list(list)
        return list

    @staticmethod
    def BuildFromJSON(json_data):
        # TODO: This function should create the tree using the provided JSON data
        #       this might need to check the type of the root node because
        #       root could be either an Operator or an Operand
        if json_data["operator_tree"]["type"]=="number":
            return OperatorTree(Operand.BuildFromJSON(json_data["operator_tree"]))
        else:
            return OperatorTree(Operator.BuildFromJSON(json_data["operator_tree"]))

        #
        # TODO: after creating the tree, it should return an instance of this
        #       class (OperatorTree), with the root value properly set up as the
        #       root node of the tree.
        raise NotImplementedError()

