"""找便利店占比高的省份，以及烟酒店最多的重点城市。只用 Python 标准库。"""
import csv

def load(name):
    with open(f"data/{name}", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

provinces = load("provinces.csv")
provinces.sort(key=lambda r: int(r["便利店"]) / int(r["合计"]), reverse=True)
print("便利店占零售门店比例最高的 5 个省份")
for r in provinces[:5]:
    print(f'{r["省份"]}  {int(r["便利店"]) / int(r["合计"]):.1%}  {int(r["便利店"]):,} 家')

cities = sorted(load("key-cities.csv"), key=lambda r: int(r["烟酒"]), reverse=True)
print("\n烟酒店最多的 5 个重点城市")
for r in cities[:5]:
    print(f'{r["城市"]}  {int(r["烟酒"]):,} 家')
