class Creature:
    def __init__(self, health):
        self.health = health
    def lower_health(self, damage):
        self.health = self.health - damage

creature1 = Creature(5)
creature2 = Creature(10)
creature3 = Creature(15)

creatures = {"Creature1"}

print (creature1.health)
while creature1.health > 0:
    creature1.lower_health(1)
    print(creature1.health)


