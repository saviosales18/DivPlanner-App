# DivPlanner

Aplicativo de linha de comando para calcular paginação de divisórias Eucatex e gerar um PDF com o diagrama e lista de materiais (BOM).

## Requisitos
- Python 3.9+

## Instalação (modo desenvolvimento)

```cmd
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .
pip install pytest
```

## Uso

Exemplo básico: parede de 15m x 2,10m com 1 porta padrão Eucatex.

```cmd
divplanner --comprimento 15m --altura 2.10m --portas 1 --saida .\saida\div_15m_2_10m.pdf
```

- `--comprimento` aceita `m` ou `cm` (ex.: `15m`, `1500cm`).
- `--altura` aceita `m` ou `cm` (padrão 2.10m). 
- `--portas` número de portas (opcional, padrão 0). 
- `--pos-portas` posições em metros a partir do início (ex.: `2.4,7.8`). 
- `--saida` caminho do PDF de saída.
 - `--janelas` número de janelas (opcional, padrão 0).
 - `--pos-janelas` posições (centro) em metros a partir do início (ex.: `3.2,10.5`).
 - `--janela-largura` largura da janela (ex.: `80cm` ou `0.8m`).
 - `--janela-altura` altura da janela (ex.: `60cm` ou `0.6m`).
 - `--janela-peitoril` altura do peitoril a partir do piso (ex.: `90cm` ou `0.9m`).

## Observações
- Painel padrão Eucatex: 120cm (largura) x 210cm (altura).
- Porta padrão Eucatex: 82cm x 210cm com ferragens listadas.
 - Janela padrão (se não informado): 80cm x 60cm, peitoril a 90cm do piso.

## Próximos passos
- Suporte a janelas e recortes especiais.
- Otimização de cortes e sobras.

## Testes

Execute os testes unitários com:

```cmd
pytest -q
```
