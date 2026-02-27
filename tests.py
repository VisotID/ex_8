__author__ = "Высоцкая И.Д."
'Модуль с тестами'

from func_module import * # подключаем модуль с функциями

"""Функция с тестами"""
def test_perim():
    assert abs(perim(1.5, 4) - 11.999) <= 0.001
    assert abs(perim(5, 5) - 36.327) <= 0.001
    assert abs(perim(4, 5) - 29.061) <= 0.001