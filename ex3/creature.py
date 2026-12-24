# *************************************************************************** #
#                                                                             #
#                                                        :::      ::::::::    #
#    creature.py                                       :+:      :+:    :+:    #
#                                                    +:+ +:+         +:+      #
#    By: alkonsta <alkonsta@student.codam.nl>      +#+  +:+       +#+         #
#                                                +#+#+#+#+#+   +#+            #
#    Created: 2026/12/24 02:18:09 by alkonsta         #+#    #+#              #
#    Updated: 2026/12/24 03:20:53 by alkonsta        ###   ########.nl        #
#                                                                             #
# *************************************************************************** #

from abc import ABC, abstractmethod


class Creature(ABC):

    def __init__(self, name: str, type: str) -> None:
        self._name: str = name
        self._type: str = type

    @property
    def name(self) -> str:
        return self._name

    @property
    def type(self) -> str:
        return self._type

    @abstractmethod
    def attack(self) -> str: ...

    def describe(self) -> str:
        return f"{self._name} is a {self._type} type Creature"


class Flameling(Creature):

    def __init__(self) -> None:
        super().__init__(self.__class__.__name__, "Fire")

    def attack(self) -> str:
        return f"{self._name} uses Ember!"


class Pyrodon(Creature):

    def __init__(self) -> None:
        super().__init__(self.__class__.__name__, "Fire/Flying")

    def attack(self) -> str:
        return f"{self._name} uses Flamethrower!"
