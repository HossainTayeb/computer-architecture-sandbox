import math

def pages_needed(size, page_size):       return math.ceil(size / page_size)
def offset_bits(page_size):              return int(math.log2(page_size))
def internal_fragmentation(size, page):  return pages_needed(size, page) * page - size
def fixed_partition_waste(size, part):   return part - size

def build_page_table(size, page_size, free_frames):
    n = pages_needed(size, page_size)
    if n > len(free_frames):
        raise ValueError("not enough free frames")
    return {p: free_frames[p] for p in range(n)}

def translate(logical, page_table, page_size):
    page, offset = divmod(logical, page_size)
    return page_table[page] * page_size + offset   # KeyError = page fault