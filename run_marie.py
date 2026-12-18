import sys
from marie.assembler import assemble
from marie.cpu import Marie

cpu = Marie(assemble(open(sys.argv[1]).read()), inputs=[int(x) for x in sys.argv[2:]])
cpu.run()
print("\n".join(cpu.log))
print("Output:", cpu.outputs)