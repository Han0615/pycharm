x = 0x81
y = 0x08

z = x >> 2; print("x >> 2 => " + str(z)); print("0x00000020 => " + str(0x00000020))
z = y >> 2; print("y >> 2 => " + str(z)); print("0x00000002 => " + str(0x00000002))
z = x >> 2; print("x << 2 => " + str(z)); print("0x00000204 => " + str(0x00000204))
z = y >> 2; print("y << 2 => " + str(z)); print("0x00000020 => " + str(0x00000020))