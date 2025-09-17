from __future__ import annotations
from typing import List
import math
from .models import PANEL, DOOR, DOOR_HW, WINDOW, WallRequest, PaginationItem, CalculationResult, WindowItem


def paginate_wall(req: WallRequest) -> CalculationResult:
    L = req.comprimento_cm
    H = req.altura_cm

    # dimensões
    panel_w = PANEL.width_cm
    door_w = DOOR.width_cm

    items: List[PaginationItem] = []

    # Distribuição simplificada: preencher da esquerda para direita com painéis,
    # substituindo por portas nas posições indicadas (se houver) e arredondando
    # a quantidade de painéis que melhor preenche o comprimento.

    # quantidade de painéis para cobrir o comprimento (sem considerar portas)
    n_panels = max(1, math.ceil(L / panel_w))

    # converter portas
    portas = max(0, req.portas or 0)
    pos_portas_cm: List[float] = []
    if req.pos_portas_m:
        pos_portas_cm = [max(0.0, p * 100.0) for p in req.pos_portas_m][:portas]
    elif portas > 0:
        # distribuir portas de forma aproximadamente uniforme se não houver posições
        step = L / (portas + 1)
        pos_portas_cm = [step * (i + 1) for i in range(portas)]

    # janelas (não mudam a largura total, mas constam no desenho/BOM)
    janelas = max(0, req.janelas or 0)
    windows: List[WindowItem] = []
    if janelas > 0:
        w_w = req.janela_width_cm if req.janela_width_cm is not None else WINDOW.width_cm
        w_h = req.janela_height_cm if req.janela_height_cm is not None else WINDOW.height_cm
        w_sill = req.janela_sill_cm if req.janela_sill_cm is not None else WINDOW.sill_height_cm
        if req.pos_janelas_m and len(req.pos_janelas_m) > 0:
            pos_win_cm = [max(0.0, p * 100.0) for p in req.pos_janelas_m][:janelas]
        else:
            step_w = L / (janelas + 1)
            pos_win_cm = [step_w * (i + 1) for i in range(janelas)]
        for xc in pos_win_cm:
            windows.append(WindowItem(width_cm=w_w, height_cm=w_h, sill_height_cm=w_sill, x_center_cm=xc))

    # construir sequência
    x = 0.0
    door_positions_built = 0
    for i in range(n_panels):
        place_door = False
        if door_positions_built < portas:
            # critério: se posição de porta cai dentro deste painel
            px = pos_portas_cm[door_positions_built] if door_positions_built < len(pos_portas_cm) else None
            if px is not None and x <= px < x + panel_w:
                place_door = True
        if place_door:
            items.append(PaginationItem(kind="door", width_cm=door_w, height_cm=H, x_start_cm=x))
            x += door_w
            door_positions_built += 1
        else:
            items.append(PaginationItem(kind="panel", width_cm=panel_w, height_cm=H, x_start_cm=x))
            x += panel_w

    # ajuste de comprimento final
    total_built = sum(it.width_cm for it in items)
    # Se passar, reduzir o último elemento proporcionalmente (folga/corte)
    if total_built > L and items:
        overflow = total_built - L
        last = items[-1]
        new_w = max(10.0, last.width_cm - overflow)  # não deixar menor que 10cm
        items[-1] = PaginationItem(kind=last.kind, width_cm=new_w, height_cm=last.height_cm, x_start_cm=last.x_start_cm)
    elif total_built < L:
        # adicionar uma faixa de fechamento (painel cortado)
        gap = L - total_built
        if gap >= 10.0:
            items.append(PaginationItem(kind="panel", width_cm=gap, height_cm=H, x_start_cm=total_built))

    # Contagem de BOM (quantidade de painéis 120cm necessários):
    # considera espaço ocupado por portas e arredonda para cima
    effective_panel_length = max(0.0, L - portas * door_w)
    panels_count = math.ceil(effective_panel_length / panel_w) if effective_panel_length > 0 else 0
    doors_count = portas

    return CalculationResult(
        total_length_cm=L,
        total_height_cm=H,
        items=items,
        panels_count=panels_count,
        doors_count=doors_count,
        windows=windows,
        windows_count=len(windows),
        hardware=DOOR_HW,
    )
