
"""
# ===============================================
#  Created by: Kenny Davila Castellanos
#              for CSC 380/480
#
#  MODIFIED BY: Matt Byars
# ===============================================
"""
from .state import State
from .map import CityMap
from .search_request import SearchRequest
from typing import List, Tuple

"""
    The Problem class. This is where most of the problem-specific logic (e.g. 
    the problem formulation) is done. For this problem in particular, we need
    two attributes: the city map and the test case (a Search Request). The 
    city map contains all the information related to the underlying navigation
    problem, while the Search Request includes all the info related to one
    specific search (e.g. starting point, targets locations, etc.). It is the 
    job of the Problem class to put these two together to generate the states,
    actions, transitions, costs and heuristics needed for search.       
"""


class Problem:
    """
        The constructor. A new instance of the Problem class should be used
        for every new search that will be executed.
    """
    def __init__(self, map: CityMap, test_case: SearchRequest):
        self.__city_map = map
        self.__current_case = test_case

    def get_city_map(self):
        return self.__city_map

    def get_current_case(self):
        return self.__current_case

    """
        Use the information from map and test case to generate the 
        Initial State for the current search problem.
        
        Hint: current_case has information about both the starting location
              and the search nodes. 
    """
    def get_initial_state(self) -> State | None:
        starting_string= self.get_current_case().get_start_location()
        target_locations= self.get_current_case().get_targets()
        boolean_list=[]
        for element in target_locations:
            boolean_list.append(False)

        starting_state= State(starting_string, boolean_list)

        return starting_state

    """
        Check if the given state object represent a goal state. This can be
        determined using information stored in the state itself and also
        in the current_case object. 
        
        Hint: Keep in mind that the goal state requires the driver to be back 
            at the same location where the trip start, and all targets should 
            have been visited.
    """
    def is_goal_state(self, state: State) -> bool:
        visited_locations=state.get_visited_targets()
        starting_string=self.get_current_case().get_start_location()
        for element in visited_locations:
            if element!=True:
                return False
        if starting_string!=state.get_location():
            return False
        else:
            return True

    """
        Given a state, this function generates a List of the Children states.
        This function basically implements the transition model. First, you 
        need to consider which locations are neighbors of current location 
        (the map class can help with that). Actions here are equal to travel
        to any of these immediate neighbors. For each of these actions, you 
        will have to generate a new state object. Keep in mind that some of 
        these locations might be part of the targets. As such, your state 
        generation process needs to correctly update the vector of visited
        nodes for the child state. 
        
        Hint: This function needs to use the city_map, the state, and the
            search_case. 
        Hint: Mind the alignment between target locations in the Search Request
            object and visited targets in the State object.  
    """
    def generate_children(self, state: State) -> List[State]:
        location=state.get_location()
        neighbors=self.get_city_map().get_neighbors(location)
        targets=self.get_current_case().get_targets()
        children=[]
        for neighbor in neighbors:
            boolean_list=state.get_visited_targets().copy()
            if neighbor in targets:
                index=targets.index(neighbor)
                boolean_list[index]=True
            child_state=State(neighbor,boolean_list)
            children.append(child_state)

        return children

    """
        Cost-Model: cost of executing the given action on the given state
              cost = Action-Cost( State, Action)
    
        Hint 1: You need to consider the location of current state
        Hint 2: The city map can give you the info you need about costs of
             traveling between neighboring locations.
        Hint 3: Do not confuse this with the straight line traveling distance 
             used to estimate the cost of traveling between non-neighboring 
             locations    
    """
    def get_action_cost(self, state: State, action: str) -> float:
        location=state.get_location()
        cost=self.get_city_map().get_cost(location, action)
        return cost

    """
        Cost-Estimation-Model: estimated cost of reaching a goal state from the
        given state. This is the Heuristic function required by A*
    
            estimated-cost = Heuristic( State)
    
        Hint 1: You need to consider the location of current state
        Hint 2: The city map can help you estimate the lower-bound of the real
            cost of traveling certain distances.
        Hint 3: The write-up offers a more detailed explanation of the function
            that you should be implementing here
    
    """
    def estimate_cost_to_solution(self, state: State) -> float:
        city_map=self.get_city_map()
        L_current= state.get_location()
        L_final= self.get_current_case().get_start_location()
        finished_boolean=True
        visited_targets= state.get_visited_targets()
        targets= self.get_current_case().get_targets()
        for location in visited_targets:
            if location==False:
                finished_boolean=False
        if finished_boolean==True:
            return self.get_city_map().get_straight_line_distance(L_current,L_final)
        L_closest= None
        L_farthest=None
        for i in range(0,len(targets)):
            if visited_targets[i]==True:
                continue
            if L_closest==None:
                L_closest=targets[i]
                L_farthest=targets[i]
            if city_map.get_straight_line_distance(targets[i], L_final)< city_map.get_straight_line_distance(L_closest, L_final):
                L_closest=targets[i]
            if city_map.get_straight_line_distance(targets[i], L_final)> city_map.get_straight_line_distance(L_farthest, L_final):
                L_farthest=targets[i]
        C_middle= city_map.get_straight_line_distance(L_closest, L_farthest)
        C_beginning=min(city_map.get_straight_line_distance(L_current, L_closest),city_map.get_straight_line_distance(L_current, L_farthest))
        C_final= city_map.get_straight_line_distance(L_closest, L_final)

        return C_beginning+C_middle+C_final
