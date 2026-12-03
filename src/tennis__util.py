"""_summary_

"""
class UTILS:

    @staticmethod
    def calc_elo(player_a_elo : float, player_b_elo : float, win_a: bool , max_change : float) -> list[float, float]:
        # player A
        h_a = 1/(1 + 10**((player_b_elo - player_a_elo)/400))
        new_a = player_a_elo + max_change * (int(win_a) - h_a)

        # player B
        h_a = 1/(1 + 10**((player_a_elo - player_b_elo)/400))
        new_b = player_b_elo + max_change * (int(not(win_a)) - h_a)

        return new_a, new_b