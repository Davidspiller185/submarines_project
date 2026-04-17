from submarines.board import render_public,render_reveal
from submarines.game import shots_left,remaining_ships
def parse_cords(raw: str, *, one_based: bool = True) -> tuple[int, int] | None:
        lst=raw.split(" ")
        x=int(lst[0])
        y=int(lst[1])
        if one_based:
            x-=1
            y-=1
        return x,y
def print_status(state: dict) -> None:
    print(render_public(state["ships"],state["shots"]))
    print(f"the shots left is:{shots_left(state)},the remaining ships is:{remaining_ships(state)}")
def print_end(state: dict, won: bool) -> None:
    if won:
        print(f"number of ships is:{state["n_ships"]},so you win")
    if not won:
        print(f"result:{render_reveal(state["ships"],state["shots"])}")
