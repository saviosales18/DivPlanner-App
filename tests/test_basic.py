from divplanner.utils import parse_length_to_cm
from divplanner.models import WallRequest
from divplanner.calculator import paginate_wall


def test_parse_length():
    assert parse_length_to_cm("15m") == 1500.0
    assert parse_length_to_cm("1500cm") == 1500.0
    assert parse_length_to_cm("2.10m") == 210.0


def test_paginate_15m_without_door():
    req = WallRequest(comprimento_cm=1500.0, altura_cm=210.0, portas=0)
    res = paginate_wall(req)
    assert res.panels_count == 13  # 1500/120 = 12.5 -> 13
    assert res.doors_count == 0


def test_paginate_15m_with_one_door():
    req = WallRequest(comprimento_cm=1500.0, altura_cm=210.0, portas=1, pos_portas_m=[6.0])
    res = paginate_wall(req)
    # espaço efetivo para painéis: 1500 - 82 = 1418 -> ceil(1418/120) = ceil(11.816..) = 12
    assert res.panels_count == 12
    assert res.doors_count == 1


def test_windows_default_distribution():
    # 15m, 2 janelas padrão, sem alterar contagem de painéis
    req = WallRequest(comprimento_cm=1500.0, altura_cm=210.0, portas=0, janelas=2)
    res = paginate_wall(req)
    assert res.panels_count == 13
    assert res.windows_count == 2
    assert len(res.windows) == 2
