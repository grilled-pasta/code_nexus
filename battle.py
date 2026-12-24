# *************************************************************************** #
#                                                                             #
#                                                        :::      ::::::::    #
#    battle.py                                         :+:      :+:    :+:    #
#                                                    +:+ +:+         +:+      #
#    By: alkonsta <alkonsta@student.codam.nl>      +#+  +:+       +#+         #
#                                                +#+#+#+#+#+   +#+            #
#    Created: 2026/12/24 03:24:18 by alkonsta         #+#    #+#              #
#    Updated: 2026/12/24 03:37:55 by alkonsta        ###   ########.nl        #
#                                                                             #
# *************************************************************************** #

from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory


def test_battle(factory1: CreatureFactory, factory2: CreatureFactory) -> None:
    base_creature_1 = factory1.create_base()
    base_creature_2 = factory2.create_base()
    print(base_creature_1.describe())
    print(" vs.")
    print(base_creature_2.describe())
    print(" fight!")
    print(base_creature_1.attack())
    print(base_creature_2.attack())


def test_factory(factory: CreatureFactory) -> None:
    base_creature = factory.create_base()
    evolved_creature = factory.create_evolved()
    for creature in [base_creature, evolved_creature]:
        print(creature.describe())
        print(creature.attack())


def main() -> None:
    factories = [FlameFactory(), TransformCreatureFactory()]
    for factory in factories:
        print("Testing factory")
        test_factory(factory)
        print()
    print("Testing battle")
    test_battle(factories[0], factories[1])


if __name__ == "__main__":
    main()
