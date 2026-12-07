"""carry: a rate in whole numbers. num pulses for every den latches, with the remainder carried, never rounded away.

Books: count * den + carry == latches * num, and 0 <= carry < den, every latch. The planted fault "if" uses
`if carry >= den` where `while` is needed: it holds for num <= den and drops pulses above it.
"""
from . import core


class Carry:
    def __init__(self, num, den):
        self.num, self.den, self.carry, self.count, self.latches = num, den, 0, 0, 0

    def tick(self):
        self.latches += 1
        self.carry += self.num
        pulses = 0
        if "if" in core.PLANTS:
            if self.carry >= self.den:
                self.carry -= self.den; pulses = 1
        else:
            while self.carry >= self.den:
                self.carry -= self.den; pulses += 1
        self.count += pulses
        return pulses

    def books(self):
        return self.count * self.den + self.carry == self.latches * self.num and 0 <= self.carry < self.den
