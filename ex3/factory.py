# *************************************************************************** #
#                                                                             #
#                                                        :::      ::::::::    #
#    factory.py                                        :+:      :+:    :+:    #
#                                                    +:+ +:+         +:+      #
#    By: alkonsta <alkonsta@student.codam.nl>      +#+  +:+       +#+         #
#                                                +#+#+#+#+#+   +#+            #
#    Created: 2026/12/24 02:52:23 by alkonsta         #+#    #+#              #
#    Updated: 2026/12/24 03:44:49 by alkonsta        ###   ########.nl        #
#                                                                             #
# *************************************************************************** #

from abc import ABC, abstractmethod

from .creature import Creature, Flameling, Pyrodon
from .capability import Shiftling, Morphagon


class CreatureFactory(ABC):

    @abstractmethod
    def create_base(self) -> Creature: ...

    @abstractmethod
    def create_evolved(self) -> Creature: ...


class FlameFactory(CreatureFactory):

    def create_base(self) -> Flameling:
        return Flameling()

    def create_evolved(self) -> Pyrodon:
        return Pyrodon()


class TransformCreatureFactory(CreatureFactory):

    def create_base(self) -> Shiftling:
        return Shiftling()

    def create_evolved(self) -> Morphagon:
        return Morphagon()
