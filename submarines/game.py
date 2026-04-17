from submarines.board import create_matrix,create_bool_matrix,in_bounds,render_public
from submarines.placment import place_random_ships
import random
def init_game(size: int, n_ships: int, max_shots: int, *, rng: random.Random | None = None) -> dict:
    dic_game={"size":size,
              "ships":create_matrix(size),
              "shots":create_bool_matrix(size),
              "n_ships":n_ships,
              "max_shots":max_shots,
              "shots_used":0}
    return dic_game
def shoot(state:dict,x:int,y:int)->tuple[bool,str]:
    bounds=in_bounds(state["size"],x,y)
    if bounds:
        if not state["shots"][x][y]:
            state["shots"][x][y]=True
            state["shots_used"] += 1
            if state["ships"][x][y]==1:
                print("shoot succeed")
                render_public(state["ships"],state["shots"])
                state["n_ships"]-=1
                return True,"you have successes your shoot"
            elif state["ships"][x][y]==0:
                print("shoot fail")
                render_public(state["ships"], state["shots"])
                return True,"you have not successes your shoot"
    return False,"you need to send another index"
def is_won(state: dict) -> bool:
    if state["n_ships"]>0:
        return False
    else:
        return True
def is_lost(state: dict) -> bool:
    if state["n_ships"]>0 and state["shots_used"]>=state["max_shots"]:
        return True
    else:
        return False
def shots_left(state: dict) -> int:
    return state["max_shots"]-state["shots_used"]
def remaining_ships(state: dict) -> int:
    return state["n_ships"]






