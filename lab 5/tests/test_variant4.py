"""Тесты для 4 варианта."""
import pytest
import subprocess
import sys
from num_series.generator import v4_series
from num_series.stats import unique_count, shannon_entropy
from num_series.moving_average import moving_median, simple_moving_average, simple_moving_average_deque

#проверка генератора ряда(1)
def test_variant4_generator():
    data = v4_series(n=1000, seed=25)
    assert len(data) == 1000
    for x in data:
        assert x == int(x)

#роверка энтропии и уникальных значений(2)
def test_variant4_stats():
    #тест на уникальные значения
    assert unique_count([1.0, 1.0, 2.0]) == 2
    #тест на энтропию
    # если все числа одинаковые, энтропия 0
    assert shannon_entropy([5.0, 5.0, 5.0]) == 0.0
    #если два разных числа, энтропия 1
    assert shannon_entropy([1.0, 2.0]) == 1.0

#проверка скользящей средней и sma(3)
def test_variant4_moving():
    data=[1.0,2.0,3.0,4.0,5.0]
    assert moving_median(data,3)==[2.0,3.0,4.0]#проверяем медиану для нечетного окна
    assert moving_median(data,4)==[2.5,3.5]#проверяем медиану для четного окна
    res1=simple_moving_average(data,3)
    res2=simple_moving_average_deque(data,3)
    assert res1==res2#сравниваем результаты через list и deque

#краевой кейс(много одинаковых значений)(4)
def test_variant4_case():
    data=[100.0,100.0,100.0,100.0,100.0]
    assert moving_median(data,3)==[100.0,100.0,100.0]
    assert shannon_entropy(data)==0.0

def test_variant4_cli():
    result=subprocess.run(
        [sys.executable, 'main.py','--variant4','--n','10']
    )
    assert result.returncode==0

