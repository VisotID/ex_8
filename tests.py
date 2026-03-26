__author__ = "Высоцкая И.Д."
'Модуль с тестами'

from func_module import * # подключаем модуль с функциями
import pytest

"""Функция с тестами"""
def test_perim():
    assert perim(1.5, 4) == pytest.approx(11.999, abs=0.001)
    assert perim(5, 5) == pytest.approx(36.327, abs=0.001)
    assert perim(4, 5) == pytest.approx(29.061, abs=0.001)