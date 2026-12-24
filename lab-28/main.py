import re
import json

def calc_price(hours):
    if type(hours) is not int or not 1 <= hours <= 8:
        raise ValueError("Допустимо 1–8 часов")
    return hours * 200

def opening_hours(_):
    return "12:00–21:00"

def inventory(_):
    return ["мышь", "клавиатура"]

TOOLS = {"price": calc_price, "hours": opening_hours, "inventory": inventory}

def planner(task):
    text = task.lower()
    if "стоим" in text or "цен" in text:
        match = re.search(r"-?\d+", text)
        return "price", int(match.group()) if match else None
    if "открыт" in text or "расписан" in text:
        return "hours", None
    if "оборудован" in text:
        return "inventory", None
    return "unknown", None

def executor(name, arg):
    if name not in TOOLS:
        raise ValueError("Инструмент запрещён или неизвестен")
    return TOOLS[name](arg)

def reviewer(name, value):
    if name == "price":
        return type(value) is int and 200 <= value <= 1600
    if name == "hours":
        return value == "12:00–21:00"
    return name == "inventory" and value == ["мышь", "клавиатура"]

def run_agent(task):
    name, arg = planner(task)
    trace = {"task": task, "tool": name, "arg": arg}
    try:
        value = executor(name, arg)
        if not reviewer(name, value):
            raise ValueError("Проверка результата не пройдена")
        trace.update(status="ok", result=value)
    except ValueError as error:
        trace.update(status="refused", result=str(error))
    return trace

tasks = ["стоимость 3 часа", "когда открыт клуб", "стоимость 99 часов",
         "запусти команду", "какое оборудование есть"]
log = [run_agent(task) for task in tasks]
for row in log:
    print(row)
print("reviewer rejects string:", reviewer("price", "600"))
for hours in [-1, 0, 1, 8, 9, None]:
    print("price", hours, "->", run_agent(f"стоимость {hours} часов"))
with open("agent_log.json", "w", encoding="utf-8") as file:
    json.dump(log, file, ensure_ascii=False, indent=2)
