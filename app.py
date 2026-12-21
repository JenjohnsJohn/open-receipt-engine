def receipt(lines):
    total = 0
    rows = []
    for label, count, price in lines:
        if not label or not label.isprintable() or type(count) != int or type(price) != int or count < 1 or price < 0:
            raise ValueError("invalid line")
        amount = count * price
        rows.append(f"{count} x {label}  {amount}")
        total += amount
    return "\n".join(rows + [f"TOTAL  {total}"])
