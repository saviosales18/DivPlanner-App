from __future__ import annotations
from dataclasses import dataclass
from typing import List, Optional

CM = 1.0
M = 100.0

@dataclass(frozen=True)
class PanelSpec:
    width_cm: float = 120.0
    height_cm: float = 210.0

@dataclass(frozen=True)
class DoorSpec:
    width_cm: float = 82.0
    height_cm: float = 210.0

@dataclass(frozen=True)
class DoorHardware:
    # Todas as medidas em cm
    requadro_liso_altura_cm: float = 211.0
    requadro_furado_altura_cm: float = 211.0
    requadro_superior_largura_cm: float = 80.6
    requadro_inferior_largura_cm: float = 80.6
    batente_lado_altura_cm: float = 212.8
    batente_superior_largura_cm: float = 83.2
    fechadura_cm: float = 9.0
    dobradica_altura_cm: float = 7.6
    dobradica_largura_cm: float = 4.8
    dobradicas_qtd: int = 3

@dataclass(frozen=True)
class WindowSpec:
    # Dimensões padrão de uma janela (assumidas na ausência de especificação)
    width_cm: float = 80.0
    height_cm: float = 60.0
    sill_height_cm: float = 90.0  # altura do peitoril (base da janela) a partir do piso

@dataclass
class WallRequest:
    comprimento_cm: float
    altura_cm: float
    portas: int = 0
    pos_portas_m: Optional[List[float]] = None  # posições da esquerda em metros
    # Janelas
    janelas: int = 0
    pos_janelas_m: Optional[List[float]] = None  # posições em metros (centro da janela)
    janela_width_cm: Optional[float] = None
    janela_height_cm: Optional[float] = None
    janela_sill_cm: Optional[float] = None

@dataclass
class PaginationItem:
    kind: str  # 'panel' ou 'door'
    width_cm: float
    height_cm: float
    x_start_cm: float

@dataclass
class WindowItem:
    width_cm: float
    height_cm: float
    sill_height_cm: float
    x_center_cm: float

@dataclass
class CalculationResult:
    total_length_cm: float
    total_height_cm: float
    items: List[PaginationItem]
    panels_count: int
    doors_count: int
    windows: List[WindowItem]
    windows_count: int
    hardware: DoorHardware

PANEL = PanelSpec()
DOOR = DoorSpec()
DOOR_HW = DoorHardware()
WINDOW = WindowSpec()
