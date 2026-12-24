class Player:
    def __init__(self,name):
        self.name = name
class Team:
    def __init__(self):
        self.players = []
    def add_player(self,a):
        self.players.append(a)
    def display_team(self):
        for a in self.players:
            print(a.name)
t1 = Team()
p1=input("Enter player name:")
p2=input("Enter player name:")
p3=input("Enter player name:")
t1.add_player(Player(p1))
t1.add_player(Player(p2))
t1.add_player(Player(p3))


t1.display_team()
        