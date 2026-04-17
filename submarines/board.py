def create_matrix(size:int,fill:int=0)->list[list[int]]:
    matrix=[]
    for i in range(size):
        matrix_lst=[]
        for j in range(size):
            matrix_lst.append(fill)
        matrix.append(matrix_lst)
    return matrix
def create_bool_matrix(size:int,fill:bool=False)->list[list[bool]]:
    matrix_bool=[]
    for i in range(size):
        matrix_lst=[]
        for j in range(size):
            matrix_lst.append(fill)
        matrix_bool.append(matrix_lst)
    return matrix_bool
def in_bounds(size: int, x: int, y: int) -> bool:
    for i in range(size):
        for j in range(size):
            if x==i and y==j:
                return True
    return False
def count_remaining_ships(ships: list[list[int]], shots: list[list[bool]]) -> int:
    remaining_ships=0
    for i in range(len(ships)):
        for j in range(len(ships[i])):
            if ships[i][j]==1 and shots[i][j]==False:
                remaining_ships+=1
    return remaining_ships
def render_public(ships: list[list[int]], shots: list[list[bool]]) -> str:
    matrix_str=[]
    for i in range(len(shots)):
        matrix_lst=[]
        for j in range(len(shots[i])):
            if not shots[i][j]:
                matrix_lst.append("o")
            if shots[i][j] and ships[i][j]==0:
                matrix_lst.append("x")
            if shots[i][j] and ships[i][j]==1:
                matrix_lst.append("v")
        matrix_str.append(matrix_lst)
    return f"the matrix is:{matrix_str}"
def render_reveal(ships: list[list[int]], shots: list[list[bool]]) -> str:
    matrix=[]
    for i in range(len(ships)):
        matrix_lst=[]
        for j in range(len(ships)):
            if ships[i][j]==1:
                if not shots[i][j]:
                    matrix_lst.append((1,"o"))
                else:
                    matrix_lst.append((1,"v"))
            elif ships[i][j]==0:
                if not shots[i][j]:
                    matrix_lst.append((0,"o"))
                else:
                    matrix_lst.append((0,"x"))
        matrix.append(matrix_lst)
    return f"the matrix is:{matrix}"











