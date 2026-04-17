from submarines.game import init_game,is_won,is_lost,shoot
from submarines import io
from submarines import placment
def play(size: int = 6, n_ships: int = 6, max_shots: int = 10, *, one_based: bool = True) -> None:
    dic=init_game(size,n_ships,max_shots)
    placment.place_random_ships(dic["ships"],dic["n_ships"])
    while not is_won(dic) and not is_lost(dic):
       cords=input("Enter a cord")
       cordi=io.parse_cords(cords,one_based=True)
       x=cordi[0]
       y=cordi[1]
       result=shoot(dic,x,y)
       print(result)
       while not result[0]:
            cords = input("Enter a cord")
            cordi = io.parse_cords(cords)
            x = cordi[0]
            y = cordi[1]
            result = shoot(dic, x, y)
            print(result)

       io.print_status(dic)
    if is_won(dic):
        io.print_end(dic,True)
    elif is_lost(dic):
        io.print_end(dic,False)
if __name__=="__main__":
    play()



