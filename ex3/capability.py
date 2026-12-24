# *************************************************************************** #
#                                                                             #
#                                                        :::      ::::::::    #
#    capability.py                                     :+:      :+:    :+:    #
#                                                    +:+ +:+         +:+      #
#    By: alkonsta <alkonsta@student.codam.nl>      +#+  +:+       +#+         #
#                                                +#+#+#+#+#+   +#+            #
#    Created: 2026/12/24 02:31:36 by alkonsta         #+#    #+#              #
#    Updated: 2026/12/24 06:11:23 by alkonsta        ###   ########.nl        #
#                                                                             #
# *************************************************************************** #

from abc import ABC, abstractmethod
from .creature import Creature


class TransformCapability(ABC):
    _transformed: bool = False

    @abstractmethod
    def transform(self) -> None:
        self._transformed = True

    @abstractmethod
    def revert(self) -> None:
        self._transformed = False


class Shiftling(Creature, TransformCapability):

    def __init__(self) -> None:
        super().__init__(self.__class__.__name__, "Normal")

    def attack(self) -> str:
        if not self._transformed:
            return f"{self._name} attacks normally."
        else:
            return f"{self._name} performs a boosted strike!"

    def transform(self) -> None:
        super().transform()
        print(f"{self._name} shifts into a sharper form!")

    def revert(self) -> None:
        super().revert()
        print(f"{self._name} returns to normal.")


class Morphagon(Creature, TransformCapability):

    def __init__(self) -> None:
        super().__init__(self.__class__.__name__, "Normal/Dragon")

    def attack(self) -> str:
        if not self._transformed:
            return f"{self._name} attacks normally."
        else:
            return f"{self._name} unleashes a devastating morph strike!"

    def transform(self) -> None:
        super().transform()
        print(f"{self._name} morphs into a dragonic battle form!")

    def revert(self) -> None:
        super().revert()
        print(f"{self._name} stabilizes its form.")
