# Day 72 - 2026-12-17 - Solar Panel Savings Calculator
# Repo: 2026-12-17-solar-panel-savings-calculator
# What it does: solar panel er watt, dine koto ghonta bhalo rod
# pay ar electricity unit er dam dile dine/mashe koto unit (kWh)
# toiri hobe, koto taka bachbe, ar panel boshanor khoroch uthte
# koto mash lagbe seta hisab kore dey.
# Useful for: basha ba dokane solar panel boshanor age khoroch ar
# sashroy er hisab age theke bujhe neya.
#
# Usage:
#   python3 solar-panel-savings-calculator.py --watt 550 --sun 4.5 --unit-price 10
#       -> 550W panel, dine 4.5 ghonta rod, unit 10 taka hole hisab
#   python3 solar-panel-savings-calculator.py --watt 550 --sun 4.5 --unit-price 10 --cost 45000
#       -> boshanor khoroch 45000 taka dile payback koto mash tao dekhabe
#   python3 solar-panel-savings-calculator.py --test
#   python3 solar-panel-savings-calculator.py   (interactive)
#
# Note: --efficiency er default 0.8 (80%) ekta starting estimate;
# panel, inverter ar tar e kichu loss hoy bole asol output kom
# hote pare. Nijer panel er kagoj dekhe change kore nile hisab
# aro sothik hobe. Unit er dam o nijer bill dekhe boshao.

import sys


def daily_units(panel_watt, sun_hours, efficiency=0.8, panels=1):
    """Dine koto unit (kWh) toiri hobe."""
    if panel_watt <= 0:
        raise ValueError("panel er watt 0 er beshi hote hobe")
    if sun_hours <= 0 or sun_hours > 24:
        raise ValueError("rod er ghonta 0 er beshi ar 24 er kom hote hobe")
    if efficiency <= 0 or efficiency > 1:
        raise ValueError("efficiency 0 er beshi ar 1 ba tar kom hote hobe")
    if panels <= 0:
        raise ValueError("panel er sonkha 0 er beshi hote hobe")
    return panel_watt * panels * sun_hours * efficiency / 1000


def monthly_saving(panel_watt, sun_hours, unit_price,
                   efficiency=0.8, panels=1, days=30):
    """Mashe koto taka bachbe."""
    if unit_price < 0:
        raise ValueError("unit er dam negative hote parbe na")
    if days <= 0:
        raise ValueError("masher din 0 er beshi hote hobe")
    units = daily_units(panel_watt, sun_hours, efficiency, panels)
    return round(units * days * unit_price, 2)


def payback_months(setup_cost, saving_per_month):
    """Boshanor khoroch uthte koto mash lagbe."""
    if setup_cost < 0:
        raise ValueError("boshanor khoroch negative hote parbe na")
    if saving_per_month <= 0:
        raise ValueError("masher sashroy 0 er beshi na hole payback ber hobe na")
    return round(setup_cost / saving_per_month, 1)


def show(panel_watt, sun_hours, unit_price, efficiency=0.8,
         panels=1, setup_cost=None):
    units_day = daily_units(panel_watt, sun_hours, efficiency, panels)
    saving = monthly_saving(panel_watt, sun_hours, unit_price,
                            efficiency, panels)
    print(f"Panel: {panels:g} ta x {panel_watt:g} watt, "
          f"dine rod {sun_hours:g} ghonta")
    print(f"Dine toiri hobe: motamuti {units_day:.2f} unit (kWh)")
    print(f"Mashe (30 dine) toiri hobe: motamuti {units_day * 30:.1f} unit")
    print(f"Unit {unit_price:g} taka hole mashe bachbe: {saving:.2f} taka")
    print(f"Bochore bachbe: motamuti {saving * 12:.2f} taka")
    if setup_cost:
        months = payback_months(setup_cost, saving)
        print(f"Boshanor khoroch {setup_cost:.0f} taka uthte lagbe: "
              f"motamuti {months:g} mash ({months / 12:.1f} bochor)")


def run_tests():
    checks = []

    def check(name, got, want):
        ok = got == want
        checks.append(ok)
        print(("PASS " if ok else "FAIL ") + f"{name}: {got} (asha {want})")

    check("550W, 4.5 ghonta, 80%", round(daily_units(550, 4.5), 3), 1.98)
    check("2 ta panel", round(daily_units(550, 4.5, panels=2), 3), 3.96)
    check("masher sashroy", monthly_saving(550, 4.5, 10), 594.0)
    check("payback mash", payback_months(45000, 594.0), 75.8)
    check("100% efficiency", daily_units(1000, 5, efficiency=1), 5.0)
    try:
        daily_units(0, 4.5)
        checks.append(False)
        print("FAIL 0 watt e bhul dhora jayni")
    except ValueError:
        checks.append(True)
        print("PASS 0 watt e bhul dhora geche")
    try:
        daily_units(550, 25)
        checks.append(False)
        print("FAIL 25 ghonta rod e bhul dhora jayni")
    except ValueError:
        checks.append(True)
        print("PASS 25 ghonta rod e bhul dhora geche")
    try:
        monthly_saving(550, 4.5, -10)
        checks.append(False)
        print("FAIL negative dam e bhul dhora jayni")
    except ValueError:
        checks.append(True)
        print("PASS negative dam e bhul dhora geche")
    if all(checks):
        print(f"\nSob test pass ({len(checks)}/{len(checks)})")
        return 0
    print(f"\nKichu test fail: {sum(checks)}/{len(checks)} pass")
    return 1


def interactive():
    print("Solar Panel Savings Calculator")
    try:
        watt = float(input("Ekta panel er watt: "))
        panels_in = input("Panel koyta (khali rakhle 1): ").strip()
        panels = float(panels_in) if panels_in else 1
        sun = float(input("Dine koto ghonta bhalo rod pay: "))
        price = float(input("Electricity unit er dam (taka, bill dekhe): "))
        cost_in = input("Boshanor mot khoroch taka (khali rakhle bad): ").strip()
        cost = float(cost_in) if cost_in else None
    except ValueError:
        print("Sothik sonkha dao.")
        return 1
    try:
        show(watt, sun, price, panels=panels, setup_cost=cost)
    except ValueError as err:
        print(err)
        return 1
    return 0


def main(argv):
    if "--test" in argv:
        return run_tests()
    args = {}
    i = 0
    while i < len(argv):
        if argv[i].startswith("--") and i + 1 < len(argv):
            args[argv[i][2:]] = argv[i + 1]
            i += 2
        else:
            i += 1
    if "watt" in args and "sun" in args and "unit-price" in args:
        try:
            show(float(args["watt"]), float(args["sun"]),
                 float(args["unit-price"]),
                 float(args.get("efficiency", 0.8)),
                 float(args.get("panels", 1)),
                 float(args["cost"]) if "cost" in args else None)
        except ValueError as err:
            print(err)
            return 1
        return 0
    return interactive()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
