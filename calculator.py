
# =========================================
#  Created by: Kenny Davila Castellanos
#      For: CSC 480 - AI 1
#
#  Modified by: Matt Byars
#  Modified When: 9/16/2026
# =========================================


import sys
import json

from CSC480_Calculator import OperatorTree, Operator, Operand


def stack_based_evaluation(post_order):
    stack= []
    
    for element in post_order:
        if isinstance(element, Operand):
            stack.append(element.get_value())
        else:
            e1=stack.pop()
            e2=stack.pop()
            if element.get_value() == "+":
                e3=e2+e1
                stack.append(e3)
            elif element.get_value()== "-":
                e3=e2-e1
                stack.append(e3)
            elif element.get_value()== "*":
                e3=e2*e1
                stack.append(e3)
            else:
                e3=e2/e1
                stack.append(e3)
    return stack.pop()

    # First the function takes a list operands and operators in post order ordering
    # Then it creates a empty list. This will be my stack
    # Afterwards I use a for loop to iterate through each element in the post order list
    # It checks if the element is an operand or operator using is intance in an if else statement.
    # If it is an operand, its value simply gets added to the stack.
    # If it is an operator. it pops 2 elements off of the stack, uses the given operation on those two elements
    # Then it pushes the result onto the stack. 
    # Once you have gone through the whole post_order list, you will have one number and that is the answer.


def main():
    # handling the command line arguments , given do not change!
    if len(sys.argv) < 2:
        print("Usage:")
        print(f"\tpython {sys.argv[0]} filename")
        return

    file_name=sys.argv[1]
    with open(file_name) as file:
        json_dict=json.load(file)

    tree=OperatorTree.BuildFromJSON(json_dict)

    print(f"Expression: {json_dict["_annotation"]}")

    tree_evaluation=tree.evaluate()
    print(f"Tree Evaluation: {tree_evaluation}")

    post_list=tree.post_order_list()

    print(f"Post Order List: {post_list}")


    stack_eval=stack_based_evaluation(post_list)

    print(f"Stack Evaluation: {stack_eval}")



if __name__ == "__main__":
    main()

