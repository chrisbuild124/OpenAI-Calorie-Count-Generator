import requests
import pytest

url = "http://localhost:7023/count-calories"

# ----------------------------
# Tests for app.py
# ----------------------------
def test_1():
    data = {
        "input": "3.5 eggs, 4 slices of honey wheat toast, 4 bob evan sausage patties, I added 1 glass milk"
    }
    result = requests.post(url, json=data)
    result = result.json()
    assert 'error' not in result
    assert 900 <= int(result['total_calories']) <= 1100, f"Result {result} is out of range"

def test_2():
    data = {
        "input": "glass of normal water"
    }
    result = requests.post(url, json=data)
    result = result.json()
    assert 'error' not in result
    assert 0 <= int(result['total_calories']) <= 5, f"Result {result} is out of range"

def test_3():
    data = {
        "input": "panda express bowl that has orange chicken as entree and fried rice as side"
    }
    result = requests.post(url, json=data)
    result = result.json()
    assert 'error' not in result
    assert 800 <= int(result['total_calories']) <= 1100, f"Result {result} is out of range"

def test_4():
    data = {
        "input": "1 single McDonalds cheeseburger plain"
    }
    result = requests.post(url, json=data)
    result = result.json()
    assert 'error' not in result
    assert 250 <= int(result['total_calories']) <= 350, f"Result {result} is out of range"

def test_5():
    data = {
        "input": "Naf Naf fries"
    }
    result = requests.post(url, json=data)
    result = result.json()
    assert 'error' not in result
    assert 300 <= int(result['total_calories']) <= 450, f"Result {result} is out of range"

def test_5():
    data = {
        "input": "Starbucks 16 oz latte plain"
    }
    result = requests.post(url, json=data)
    result = result.json()
    assert 'error' not in result
    assert 150 <= int(result['total_calories']) <= 350, f"Result {result} is out of range"

if __name__ == '__main__':
    pytest.main([__file__, "-v"])