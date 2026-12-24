# *************************************************************************** #
#                                                                             #
#                                                        :::      ::::::::    #
#    tournament.py                                     :+:      :+:    :+:    #
#                                                    +:+ +:+         +:+      #
#    By: alkonsta <alkonsta@student.codam.nl>      +#+  +:+       +#+         #
#                                                +#+#+#+#+#+   +#+            #
#    Created: 2026/12/24 04:38:40 by alkonsta         #+#    #+#              #
#    Updated: 2026/12/24 06:12:12 by alkonsta        ###   ########.nl        #
#                                                                             #
# *************************************************************************** #

from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import AggressiveStrategy, BattleStrategy, NormalStrategy, \
        InvalidCreatureException


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved\n")
    for i, (f1, s1) in enumerate(opponents):
        for f2, s2 in opponents[i + 1:]:
            print("* Battle *")
            o1 = f1.create_base()
            o2 = f2.create_base()
            print(o1.describe())
            print(" vs.")
            print(o2.describe())
            print(" now fight!")
            s1.act(o1)
            s2.act(o2)
    print()


def main() -> None:
    flame_factory = FlameFactory()
    transform_factory = TransformCreatureFactory()
    normal_strategy = NormalStrategy()
    aggressive_strategy = AggressiveStrategy()

    print("Tournament 0 (basic)")
    print(" [ (Flameling+Normal), (Shiftling+Aggressive) ]")
    tournament0: list[tuple[CreatureFactory, BattleStrategy]] = [
            (flame_factory, normal_strategy),
            (transform_factory, aggressive_strategy)
            ]
    battle(tournament0)

    print("Tournament 1 (error)")
    print(" [ (Shiftling+Aggressive), (Flameling+Aggressive) ]")
    tournament1: list[tuple[CreatureFactory, BattleStrategy]] = [
            (transform_factory, aggressive_strategy),
            (flame_factory, aggressive_strategy)
            ]
    try:
        battle(tournament1)
    except InvalidCreatureException as e:
        print(f"Battle error, aborting tournament: {e}")


if __name__ == "__main__":
    main()
