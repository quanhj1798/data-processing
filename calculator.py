#!/usr/bin/env -S nix develop ./data_processing --command python3
import decimal


decimal.getcontext().prec = 28

# 换算常量
CONVERSION_FACTOR_ATOMIC_UNIT_TO_ELECTRON_VOLT = decimal.Decimal(
    '2.72113838565563E+01'
)
CONVERSION_FACTOR_ATOMIC_UNIT_TO_WAVENUMBER = decimal.Decimal(
    '2.19474631370540E+05'
)
CONVERSION_FACTOR_ATOMIC_UNIT_TO_KILOJOULE_PER_MOLE = decimal.Decimal(
    '2.62549961709828E+03'
)

# 计算
calculation_result = decimal.Decimal('1') + decimal.Decimal('2')
print(f'{calculation_result:.15f}')
