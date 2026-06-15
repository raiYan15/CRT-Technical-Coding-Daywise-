from pathlib import Path

obj = []
vertices = []
faces = []

def add_box(x, y, z, w, d, h):
    base = len(vertices) + 1
    v = [
        (x, y, z),
        (x + w, y, z),
        (x + w, y + d, z),
        (x, y + d, z),
        (x, y, z + h),
        (x + w, y, z + h),
        (x + w, y + d, z + h),
        (x, y + d, z + h),
    ]
    vertices.extend(v)
    f = [
        (base, base + 1, base + 2, base + 3),
        (base + 4, base + 5, base + 6, base + 7),
        (base, base + 1, base + 5, base + 4),
        (base + 1, base + 2, base + 6, base + 5),
        (base + 2, base + 3, base + 7, base + 6),
        (base + 3, base, base + 4, base + 7),
    ]
    faces.extend(f)

# Rough campus blocks (concept model)
add_box(0, 0, 0, 20, 12, 8)      # A-Block
add_box(24, 0, 0, 22, 14, 10)    # H-Block
add_box(12, 20, 0, 24, 16, 12)   # N-Block
add_box(-18, 18, 0, 26, 18, 12)  # U-Block
add_box(48, 16, 0, 18, 18, 16)   # Boys Hostel
add_box(-30, 40, 0, 18, 14, 14)  # Vignan LARA
add_box(-8, 40, 0, 22, 16, 14)   # Vignan LARA 2

for v in vertices:
    obj.append(f"v {v[0]} {v[1]} {v[2]}")
for f in faces:
    obj.append("f " + " ".join(map(str, f)))

output_path = Path(__file__).with_suffix('.obj')
output_path.write_text("\n".join(obj))

print(output_path)
