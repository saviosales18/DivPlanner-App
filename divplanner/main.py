from __future__ import annotations
import os
import argparse
from .utils import parse_length_to_cm
from .models import WallRequest
from .calculator import paginate_wall
from .pdf import draw_pdf


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="divplanner",
        description="Calcula paginação de divisórias Eucatex e gera PDF do diagrama.",
    )
    p.add_argument("--comprimento", required=True, help="Comprimento total (ex.: 15m, 1500cm)")
    p.add_argument("--altura", default="2.10m", help="Altura total (ex.: 2.10m, 210cm). Padrão: 2.10m")
    p.add_argument("--portas", type=int, default=0, help="Quantidade de portas")
    p.add_argument(
        "--pos-portas",
        default=None,
        help="Posições das portas a partir da esquerda em metros, separadas por vírgula (ex.: 2.4,7.8)",
    )
    # Janelas
    p.add_argument("--janelas", type=int, default=0, help="Quantidade de janelas")
    p.add_argument(
        "--pos-janelas",
        default=None,
        help="Posições das janelas (centro) a partir da esquerda em metros, separadas por vírgula",
    )
    p.add_argument("--janela-largura", default=None, help="Largura da janela (ex.: 80cm ou 0.8m)")
    p.add_argument("--janela-altura", default=None, help="Altura da janela (ex.: 60cm ou 0.6m)")
    p.add_argument("--janela-peitoril", default=None, help="Altura do peitoril (base da janela) (ex.: 90cm ou 0.9m)")
    p.add_argument("--saida", default="divplanner_output.pdf", help="Arquivo PDF de saída")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    comprimento_cm = parse_length_to_cm(args.comprimento)
    altura_cm = parse_length_to_cm(args.altura)

    pos_portas_m = None
    if args.pos_portas:
        try:
            pos_portas_m = [float(x.replace(",", ".")) for x in args.pos_portas.split(",") if x.strip()]
        except ValueError:
            parser.error("--pos-portas inválido. Use números separados por vírgula, em metros (ex.: 2.4,7.8)")

    # Janelas
    pos_janelas_m = None
    if args.pos_janelas:
        try:
            pos_janelas_m = [float(x.replace(",", ".")) for x in args.pos_janelas.split(",") if x.strip()]
        except ValueError:
            parser.error("--pos-janelas inválido. Use números separados por vírgula, em metros")
    janela_width_cm = parse_length_to_cm(args.janela_largura) if args.janela_largura else None
    janela_height_cm = parse_length_to_cm(args.janela_altura) if args.janela_altura else None
    janela_sill_cm = parse_length_to_cm(args.janela_peitoril) if args.janela_peitoril else None

    req = WallRequest(
        comprimento_cm=comprimento_cm,
        altura_cm=altura_cm,
        portas=max(0, int(args.portas or 0)),
        pos_portas_m=pos_portas_m,
        janelas=max(0, int(args.janelas or 0)),
        pos_janelas_m=pos_janelas_m,
        janela_width_cm=janela_width_cm,
        janela_height_cm=janela_height_cm,
        janela_sill_cm=janela_sill_cm,
    )

    result = paginate_wall(req)

    out_path = args.saida
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    draw_pdf(result, out_path)

    # Saída resumida no console
    print("DivPlanner - Resumo")
    print(f"Comprimento: {comprimento_cm/100:.2f} m | Altura: {altura_cm/100:.2f} m")
    print(f"Painéis (120x210): {result.panels_count}")
    print(f"Portas (82x210): {result.doors_count}")
    print(f"Janelas: {result.windows_count}")
    print(f"PDF salvo em: {os.path.abspath(out_path)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
