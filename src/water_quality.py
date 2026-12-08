"""水质指数（WQI）计算。

参考常用水质指数构造方式：三个指标分别做对数归一化后加权求和
    WQI = 0.3·I1 + 0.4·I2 + 0.3·I3
其中 I1 为菌落总数（CFU/mL），I2 为总大肠菌群（MPN/100mL），I3 为大肠埃希氏菌（MPN/100mL）。

WQI 越大表示污染越严重；>= 1 视为不达标。
"""

import sys
from math import log10

# 各指标的基准值（低于该值按达标处理，指数取 1）
BASELINE_COLONIES = 100.0     # CFU/mL
BASELINE_COLIFORM = 0.3       # MPN/100mL
BASELINE_ECOLI = 0.3          # MPN/100mL

THRESHOLD = 1.0               # WQI > 1 视为不达标


def _index(value: float, baseline: float) -> float:
    """单个指标的指数：不超基准取 1，超出按对数增长。"""
    if value <= baseline:
        return 1.0
    return 1.0 + log10(value / baseline)


def calculate_water(total_colonies: float,
                    total_coliform: float,
                    total_escherichia_coli: float) -> float:
    """返回综合水质指数 WQI。

    :param total_colonies: 菌落总数 CFU/mL
    :param total_coliform: 总大肠菌群 MPN/100mL
    :param total_escherichia_coli: 大肠埃希氏菌 MPN/100mL
    """
    if total_colonies <= 0 or total_coliform <= 0 or total_escherichia_coli <= 0:
        raise ValueError('检测值必须为正数')

    i1 = _index(total_colonies, BASELINE_COLONIES)
    i2 = _index(total_coliform, BASELINE_COLIFORM)
    i3 = _index(total_escherichia_coli, BASELINE_ECOLI)

    return 0.3 * i1 + 0.4 * i2 + 0.3 * i3


def main():
    try:
        colonies = float(input('菌落总数 (CFU/mL): '))
        coliform = float(input('总大肠菌群 (MPN/100mL): '))
        ecoli = float(input('大肠埃希氏菌 (MPN/100mL): '))
    except ValueError:
        print('输入无效：请填写数字', file=sys.stderr)
        return 1

    wqi = calculate_water(colonies, coliform, ecoli)

    # 恰好等于 1 表示三项都在基准线上，算达标；超过才算不达标
    if wqi > THRESHOLD:
        print(f'WQI = {wqi:.4f}  ->  不达标')
        return 1

    print(f'WQI = {wqi:.4f}  ->  达标')
    return 0


if __name__ == '__main__':
    sys.exit(main())
