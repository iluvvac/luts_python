import math

def generate_vintage_blend_lut(filename="Vintage_GreenOrange.cube"):
    CONTRAST = 0.1
    LIFT_BLACKS = 30 / 255.0

    RED_MULTIPLIER = 1.12
    GREEN_MULTIPLIER = 1.03
    BLUE_MULTIPLIER = 0.85

    SHADOW_GREEN_TINT = 0.04

    lut_r = []
    lut_g = []
    lut_b = []

    for i in range(256):
        x = i / 255.0

        curve = x - (CONTRAST * math.sin(2 * math.pi * x))
        curve = LIFT_BLACKS + (curve * (1.0 - LIFT_BLACKS))

        r_val = curve * RED_MULTIPLIER
        g_val = curve * GREEN_MULTIPLIER
        b_val = curve * BLUE_MULTIPLIER

        g_val += SHADOW_GREEN_TINT * pow(1.0 - x, 2)

        r_val = max(0.0, min(1.0, r_val))
        g_val = max(0.0, min(1.0, g_val))
        b_val = max(0.0, min(1.0, b_val))

        lut_r.append(f"{r_val:.6f}")
        lut_g.append(f"{g_val:.6f}")
        lut_b.append(f"{b_val:.6f}")

    with open(filename, "w") as f:
        f.write('TITLE "Vintage_GreenOrange"\n')
        f.write('LUT_1D_SIZE 256\n')
        
        for i in range(256):
            f.write(f"{lut_r[i]} {lut_g[i]} {lut_b[i]}\n")

    print(f"Generated {filename}")

if __name__ == "__main__":
    generate_vintage_blend_lut()