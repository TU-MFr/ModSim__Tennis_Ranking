"""
Docstring for tennis__cls


"""
from random import random

class CONST:
    PLAYER_FATIGUE_WEIGHT = 0.5             # [0, 1]    //alpha
    PLAYER_MOMENTUM_WEIGHT = 0.2             # [0, 1]   //gamma
    PLAYER_SERVE_WEIGHT = 0.1             # [0, 1]      //delta


class Player:
    def __self__(self, pid : int) -> object:
        self.id : int = pid
        self.name : str                     
        self.base_skill : float             # (0.0, 1.0)
        self.stamina : float                # (0.0, 1.0)   
        self.m_stenght : float              # (0.0, 1.0)
        self.surf_pref : float              # [0.8, 1.2]
        self.fatigue : float = 0.0          # (0.0, 1.0)
        self.momentum : float = 0.0         # [-1.0, 1.0]
        self.elo: int = 1500                # see task 2
        self.eff_skill : float              # serve Bonus will be added at later point for simplicity since it changes all the time
        

    def gen_stats(self) -> None:
        #TODO Statpoints with distr. system

        self.base_skill = random(0.0, 1.0)
        self.stamina = random(0.0, 1.0)
        self.m_stenght = random(0.0, 1.0)
        self.surf_pref = random(0.8, 1.2)

    def calc_eff_skill(self) -> None:
        self.eff_skill = self.base_skill * self.surf_pref * (1 - CONST.PLAYER_FATIGUE_WEIGHT * self.fatigue) + CONST.PLAYER_MOMENTUM_WEIGHT * self.momentum          # + CONST.PLAYER_SERVE_WEIGHT * int(is_serving)


    # Save plaver do JSON string
    def to_json(self) -> str:
        json_str : str
        return json_str
    
    # Json String to player object
    def from_json(self) -> bool:

        return True                         # if sucessfull
        return False                        # if fail

    # GET and SET
    #############

    # Elo
    def get_elo(self) -> float:
        return self.elo
    def set_elo(self, elo: float) -> None:
        self.elo = elo

    # Fatigue
    def get_fatigue(self) -> float:
        return self.fatigue
    def set_fatigue(self, fatigue: float) -> None:
        self.fatigue = fatigue

    # Momentum
    def get_momentum(self) -> float:
            return self.momentum
    def set_momentum(self, momentum: float) -> None:
            self.momentum = momentum

    # effective skill
    def get_eff_skill(self) -> float:
        return self.eff_skill

    # hard Stats
    def get_stats(self) -> dict:
        return {
                "name": self.name,
                "id": self.id,
                "base_skill": self.base_skill,
                "stamina": self.stamina,
                "m_strenght": self.m_stenght,
                "surf_pref": self.surf_pref
                }
    
class Field:
    def __self__(self, id : int):
        self.ground_type : str
        self.condition : float              #TODO for future calc
        self.id : int = id 
        self.name : str                     #idk maybe usefull for visu

class Match:
    def __self__(self, id : int):
        self.id : int

class Tournament:
    def __self__(self, id : int):
        self.id : int = id
        self.players : list[Player]             # player.id
        self.fields : list[Field]               # field.id
        self.bracket : list[list[Match]]

    def gen_bracket(self) -> bool:

        if not(len(self.players) >= 2 and (len(self.players) & (len(self.players) - 1)) == 0):
            raise Exception("Playercount invalid, must be 2^n!")

        if len(self.fields) < 1:
            raise Exception("No playable fields availabele!")

    def play(self):
        return None