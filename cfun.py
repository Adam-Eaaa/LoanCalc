#!/usr/bin/env python3
# -*- coding:utf-8 -*-
"""
Description: Module file for loan calculator.
"""

from decimal import Decimal, ROUND_HALF_UP

class Terminated(Exception):
    def __str__(self):
        return 'Repayment terminated.'


class EmiCalc:
    def __init__(self, x0, rate, period):
        self.remain = Decimal(x0).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        self.rate = Decimal(rate)
        self.period = period
        self.pay_sum = 0

    def calc(self):
        try:
            self.pay_sum = 0
            monthly_payment = (self.rate + 1) ** self.period * self.rate * self.remain / (
                    (self.rate + 1) ** self.period - 1)
            monthly_payment = monthly_payment.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            for i in range(1, self.period):
                assert self.remain != 0
                remain = self.remain
                interests = (remain * self.rate).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
                self.remain -= (monthly_payment - interests)
                self.pay_sum += monthly_payment
                yield monthly_payment, interests, monthly_payment - interests, self.remain  # 月供，利息，本金，剩余本金
            assert self.remain != 0
            remain = self.remain
            interests = (remain * self.rate).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            pay = remain + interests
            self.remain = 0
            self.pay_sum += remain + interests
            yield pay, interests, remain, self.remain
        except AssertionError:
            raise Terminated() from None



    def terminate(self):
        try:
            assert self.remain != 0
        except AssertionError:
            raise Terminated() from None
        remain = self.remain
        interests = (remain * self.rate).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        pay = remain + interests
        self.remain = 0
        self.pay_sum += pay
        return pay, interests, remain, self.remain


class EpCalc:
    def __init__(self, x0, rate, period):
        self.remain = Decimal(x0).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        self.rate = Decimal(rate)
        self.period = period
        self.monthly_principal = (Decimal(x0) / period).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP)
        self.pay_sum = 0

    def terminate(self):
        try:
            assert self.remain != 0
            remain = self.remain
            principal = remain
            interests = (remain * self.rate).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            pay = principal + interests
            self.remain = 0
            self.pay_sum += pay
            return pay, interests, principal, self.remain
        except AssertionError:
            raise Terminated() from None

    def calc(self):
        try:
            self.pay_sum = 0
            for i in range(1, self.period):
                assert self.remain != 0
                remain = self.remain
                self.remain -= self.monthly_principal
                interests = (remain * self.rate).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
                pay = self.monthly_principal + interests
                self.pay_sum += pay
                yield pay, interests, self.monthly_principal, self.remain
            yield self.terminate()
        except AssertionError:
            raise Terminated() from None

