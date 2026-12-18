class Creature:
    def __init__(self, name, health):
        self.health = health
        self.name = name
    def lower_health(self, damage):
        self.health = self.health - damage

creature1 = Creature("c1", 5)
creature2 = Creature("c2", 10)
creature3 = Creature("c3", 15)

creatures = [creature1, creature2, creature3]

# print (creature1.health)
# while creature1.health > 0:
#     creature1.lower_health(1)
#     print(creature1.health)


# for creature in creatures:
#     while creature.health > 0:
#         creature.lower_health(1)
#         print("Lowered creature", creature.name, "by 1. New creature heath:", creature.health)
while len(creatures) > 0:
    for creature in creatures[:]:
        if creature.health <= 0:
            print("Creature", creature.name, "has died!")
            creatures.remove(creature)
        else:
            creature.lower_health(1)
            print("Lowered creature", creature.name, "by 1. New creature heath:", creature.health)