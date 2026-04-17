import random
def place_random_ships(ships: list[list[int]], n: int) -> None:
    matrix_len=len(ships)
    for s in range(n):
        n_row=random.randint(0,matrix_len-1)
        n_collum=random.randint(0,matrix_len-1)
        ships[n_row][n_collum]=1

