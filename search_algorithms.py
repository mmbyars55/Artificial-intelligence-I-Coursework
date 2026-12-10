
"""
# ===============================================
#  Created by: Kenny Davila Castellanos
#              for CSC 380/480
#
#  MODIFIED BY: Matt Byars
# ===============================================
"""

import time
import heapq

from .search_result import SearchResults
from .search_tree_node import SearchTreeNode

from AI1_HW_Problem.problem import Problem
from AI1_HW_Problem.search_request import SearchRequest

class SearchAlgorithms:
    BreadthFirstSearch = 0
    UniformCostSearch = 1
    AStarSearch = 2

    """
        Implementation of the Breadth-first Search (BFS) algorithm. The only input
        required is the problem, which includes a reference to current CityMap and 
        current Search Request. The function needs to compute and store search 
        results and other statistics inside of a SearchResults object. 
    """
    @staticmethod
    def breadth_first_search(problem: Problem) -> SearchResults:
        #Given city map and test case output : searchresults which is
        #Solution Path (list of strings), Solution cost (float), nodes reached, nodes explored
        root_state=problem.get_initial_state()
        reached={root_state.get_representation()}
        explored=0
        x=SearchTreeNode(None,None,root_state,0)
        queue=[x]
        while len(queue)>=1:
            node=queue.pop(0)
            explored+=1
            if problem.is_goal_state(node.get_state()):
                path=node.path_to_root()
                solution_cost=node.get_path_cost()
                return SearchResults(path, solution_cost, len(reached), explored)
            new_states=problem.generate_children(node.get_state())
            for child_state in new_states:
                if (child_state.get_representation() in reached)==True:
                    continue
                else:
                    child_node=SearchTreeNode(node, child_state.get_location(), child_state, 
                                              problem.get_action_cost(node.get_state(), child_state.get_location()) + node.get_path_cost())
                    queue.append(child_node)
                    reached.add(child_state.get_representation())

                    
            
        return SearchResults(None,None,len(reached), explored)

    """
        Implementation of the Uniform Cost Search (UCS) algorithm. The only input
        required is the problem, which includes a reference to current CityMap and 
        current Search Request. The function needs to compute and store search 
        results and other statistics inside of a SearchResults object. 
    """
    @staticmethod
    def uniform_cost_search(problem: Problem) -> SearchResults:
        #Given city map and test case output : searchresults which is
        #Solution Path (list of strings), Solution cost (float), nodes reached, nodes explored
        root_state=problem.get_initial_state()
        explored=0
        x=SearchTreeNode(None,None,root_state,0)
        reached={root_state.get_representation():x}
        priority_queue=[(x.get_path_cost(),x)]
        while len(priority_queue)>=1:
            node=heapq.heappop(priority_queue)[1]
            explored+=1
            if problem.is_goal_state(node.get_state()):
                path=node.path_to_root()
                solution_cost=node.get_path_cost()
                return SearchResults(path, solution_cost, len(reached), explored)
            new_states=problem.generate_children(node.get_state())
            for child_state in new_states:
                child_node=SearchTreeNode(node, child_state.get_location(), child_state, 
                                                              problem.get_action_cost(node.get_state(), child_state.get_location()) + node.get_path_cost())
                if (child_state.get_representation() in reached) and (child_node.get_path_cost()>=reached[child_state.get_representation()].get_path_cost())==True:
                    continue
                else:
                    heapq.heappush(priority_queue, (child_node.get_path_cost(),child_node))
                    reached[child_state.get_representation()]=child_node
                    
            
        return SearchResults(None,None,len(reached), explored)
    """
        Implementation of the A* Search algorithm. The only input
        required is the problem, which includes a reference to current CityMap and 
        current Search Request. The function needs to compute and store search 
        results and other statistics inside of a SearchResults object. 
    """
    @staticmethod
    def A_start_search(problem: Problem) -> SearchResults:
        #Given city map and test case output : searchresults which is
        #Solution Path (list of strings), Solution cost (float), nodes reached, nodes explored
        root_state=problem.get_initial_state()
        explored=0
        x=SearchTreeNode(None,None,root_state,0)
        reached={root_state.get_representation():x}
        priority_queue=[(x.get_path_cost()+problem.estimate_cost_to_solution(root_state),x)]
        while len(priority_queue)>=1:
            node=heapq.heappop(priority_queue)[1]
            explored+=1
            if problem.is_goal_state(node.get_state()):
                path=node.path_to_root()
                solution_cost=node.get_path_cost()
                return SearchResults(path, solution_cost, len(reached), explored)
            new_states=problem.generate_children(node.get_state())
            for child_state in new_states:
                child_node=SearchTreeNode(node, child_state.get_location(), child_state, 
                                                              problem.get_action_cost(node.get_state(), child_state.get_location()) + node.get_path_cost())
                if (child_state.get_representation() in reached) and (child_node.get_path_cost()>=reached[child_state.get_representation()].get_path_cost())==True:
                    continue
                else:
                    heapq.heappush(priority_queue, (child_node.get_path_cost()+ problem.estimate_cost_to_solution(child_state),child_node))
                    reached[child_state.get_representation()]=child_node
                    
            
        return SearchResults(None,None,len(reached), explored)

    """
        Auxiliary function for printing search results 
    """
    @staticmethod
    def print_solution_details(test_case: SearchRequest, search_results: SearchResults, search_time: float):
        if search_results.get_solution() is None:
            print(" --> No Solution was found!")
        else:
            # this part is just for formatting... with highlight for important nodes in the path
            tempo_list = []
            for value in [test_case.get_start_location()] + search_results.get_solution():
                if value == test_case.get_start_location():
                    tempo_list.append(f"[{value}]")
                elif value in test_case.get_targets():
                    tempo_list.append(f"({value})")
                else:
                    tempo_list.append(value)
            full_path = " -> ".join(tempo_list)
            print(f" --> Solution found: {full_path}")
            print(f" --> Solution Cost: {search_results.get_cost()}")
        print(f" --> Nodes Reached: {search_results.reached_nodes_count()}")
        print(f" --> Nodes Explored: {search_results.explored_nodes_count()}")
        print(f" --> Search Time (s): {search_time}")

    """
        Auxiliary Function for running the search algorithm specified, 
        and printing the results and statistics.
    """
    @staticmethod
    def search(problem: Problem, algorithm: int):
        # Note: This code might look awkward, but this is intentional
        # the idea is to NOT count the print operation as part of the search time
        if algorithm == SearchAlgorithms.BreadthFirstSearch:
            print("\n - Running Breadth-First Search")
        elif algorithm == SearchAlgorithms.UniformCostSearch:
            print("\n - Running Uniform Cost Search")
        elif algorithm == SearchAlgorithms.AStarSearch:
            print("\n - Running A Star Search")
        else:
            raise Exception(f"Invalid Search Algorithm: {algorithm}")

        start_time = time.time()
        if algorithm == SearchAlgorithms.BreadthFirstSearch:
            solution = SearchAlgorithms.breadth_first_search(problem)
        elif algorithm == SearchAlgorithms.UniformCostSearch:
            solution = SearchAlgorithms.uniform_cost_search(problem)
        else:
            # by default, assume it is the A* algorithm
            solution = SearchAlgorithms.A_start_search(problem)
        end_time = time.time()
        total_time = end_time - start_time

        SearchAlgorithms.print_solution_details(problem.get_current_case(), solution, total_time)

