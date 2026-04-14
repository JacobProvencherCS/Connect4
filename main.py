import numpy as np

# todo : implement error input proofing (if 0 <= input >=7, then raise Connect4Error("Ce numéro de colonne est invalide.")
# todo : comment déterminer un gagnant? (4 horizontally, 4 vertically, 4 negative diagonal, 4 positive diagonal)
# todo : pyglet UI window display


class Connect4:

    def __init__(self):

        self.grid = np.zeros((7, 6), dtype=int)
        print(self)

    def __str__(self):

        result = ""
        for i in range(5, -1, -1):
            for j in range(7):
                result += str(self.grid[j][i])
            result += "\n"

        return result

    def __setitem__(self, key, value):

        if self.is_valid_placement(key - 1):
            for i in range(6):
                if self.grid[key - 1, i] == 0:
                    self.grid[key - 1, i] = value
                    break

    def __bool__(self):
        return False

    def is_valid_placement(self, row: int):
        return 0 <= row <= 6

    def mainloop(self):

        player_turn = 1
        max_move_counter = 10

        while max_move_counter > 0:
            row_input = int(input("Entrez un numéro de colonne: "))
            game[row_input] = player_turn
            player_turn = 2 if player_turn == 1 else 1
            print(self)
            max_move_counter -= 1


if __name__ == "__main__":
    game = Connect4()
    game.mainloop()
