OPS = {0x0:"JnS",0x1:"Load",0x2:"Store",0x3:"Add",0x4:"Subt",0x5:"Input",
       0x6:"Output",0x7:"Halt",0x8:"Skipcond",0x9:"Jump",0xA:"Clear",
       0xB:"AddI",0xC:"JumpI",0xD:"LoadI",0xE:"StoreI"}

def signed(v):
    v &= 0xFFFF
    return v - 0x10000 if v & 0x8000 else v

class Marie:
    def __init__(self, program, inputs=()):
        self.mem = [0] * 4096
        self.mem[:len(program)] = program
        self.AC = self.IR = self.MAR = self.MBR = self.PC = 0
        self.inputs, self.outputs, self.log = list(inputs), [], []
        self.halted = False

    def _read(self, addr):
        self.MAR, self.MBR = addr, self.mem[addr]
        self.log.append(f"  MAR <- {addr:03X}; MBR <- M[MAR] = {self.MBR:04X}")

    def step(self):
        self.MAR = self.PC
        self.MBR = self.mem[self.MAR]
        self.IR = self.MBR
        self.PC += 1
        op, x = self.IR >> 12, self.IR & 0xFFF
        self.log.append(f"{self.MAR:03X}: {OPS[op]} {x:03X}  (IR={self.IR:04X})")
        self.log.append("  fetch: MAR<-PC; MBR<-M[MAR]; IR<-MBR; PC<-PC+1")
        if   op == 0x1: self._read(x); self.AC = self.MBR
        elif op == 0x2: self.MAR, self.MBR = x, self.AC; self.mem[x] = self.MBR
        elif op == 0x3: self._read(x); self.AC = (self.AC + self.MBR) & 0xFFFF
        elif op == 0x4: self._read(x); self.AC = (self.AC - self.MBR) & 0xFFFF
        elif op == 0x5: self.AC = self.inputs.pop(0) & 0xFFFF
        elif op == 0x6: self.outputs.append(signed(self.AC))
        elif op == 0x7: self.halted = True
        elif op == 0x8:
            c, a = (x >> 10) & 3, signed(self.AC)
            if (c == 0 and a < 0) or (c == 1 and a == 0) or (c == 2 and a > 0):
                self.PC += 1
        elif op == 0x9: self.PC = x
        elif op == 0xA: self.AC = 0
        elif op == 0xB: self._read(x); self._read(self.MBR); self.AC = (self.AC + self.MBR) & 0xFFFF
        elif op == 0xC: self._read(x); self.PC = self.MBR
        elif op == 0xD: self._read(x); self._read(self.MBR); self.AC = self.MBR
        elif op == 0xE: self._read(x); self.mem[self.MBR] = self.AC
        elif op == 0x0: self.mem[x] = self.PC; self.PC = x + 1
        self.log.append(f"  AC={self.AC:04X} PC={self.PC:03X}")

    def run(self, max_steps=100_000):
        while not self.halted and max_steps:
            self.step(); max_steps -= 1