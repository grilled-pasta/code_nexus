# *************************************************************************** #
#                                                                             #
#                                                        :::      ::::::::    #
#    strategy.py                                       :+:      :+:    :+:    #
#                                                    +:+ +:+         +:+      #
#    By: alkonsta <alkonsta@student.codam.nl>      +#+  +:+       +#+         #
#                                                +#+#+#+#+#+   +#+            #
#    Created: 2026/12/24 04:01:51 by alkonsta         #+#    #+#              #
#    Updated: 2026/12/24 05:18:23 by alkonsta        ###   ########.nl        #
#                                                                             #
# *************************************************************************** #

from abc import ABC, abstractmethod

from ex3 import Creature, TransformCapability


class InvalidCreatureException(Exception):

    def __init__(self, error: str) -> None:
        super().__init__(f"Invalid Creature {error}")


class BattleStrategy(ABC):

    @abstractmethod
    def act(self, creature: Creature) -> None: ...

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool: ...


class NormalStrategy(BattleStrategy):

    def act(self, creature: Creature) -> None:
        print(creature.attack())

    def is_valid(self, creature: Creature) -> bool:
        return True


class AggressiveStrategy(BattleStrategy):

    def act(self, creature: Creature) -> None:
        if not isinstance(creature, TransformCapability):
            raise InvalidCreatureException((
                f"'{creature.name}' for this aggressive strategy"))
        creature.transform()
        print(creature.attack())
        creature.revert()

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)
