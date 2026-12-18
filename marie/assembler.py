from .cpu import OPS
MNEM = {v.upper(): k for k, v in OPS.items()}

def assemble(src):
    rows, labels, addr = [], {}, 0
    for raw in src.splitlines():
        line = raw.split("/")[0].strip()
        if "," in line:
            label, line = [p.strip() for p in line.split(",", 1)]
            labels[label] = addr
        if line:
            rows.append(line.split()); addr += 1
    prog = []
    for parts in rows:
        m = parts[0].upper()
        if m == "DEC":   prog.append(int(parts[1]) & 0xFFFF)
        elif m == "HEX": prog.append(int(parts[1], 16))
        else:
            arg = 0
            if len(parts) > 1:
                a = parts[1]
                arg = labels[a] if a in labels else int(a, 16)
            prog.append((MNEM[m] << 12) | arg)
    return prog