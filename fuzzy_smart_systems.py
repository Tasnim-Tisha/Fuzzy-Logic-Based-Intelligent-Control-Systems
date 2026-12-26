# Fuzzy Logic Project: Cruise Control and Smart Washing Machine
# No imports needed. Run: python fuzzy_smart_systems.py


def tri(x, a, b, c):
    # triangle membership function
    if x == b:
        return 1.0
    if a < x < b:
        return (x - a) / (b - a)
    if b < x < c:
        return (c - x) / (c - b)
    return 0.0


def centroid(low, high, f_low, f_mid, f_high, steps, shape_low, shape_mid, shape_high):
    # centre of gravity of the merged output shape
    top = 0.0
    bottom = 0.0
    for i in range(steps + 1):
        x = low + (high - low) * i / steps
        y = max(min(f_low, shape_low(x)), min(f_mid, shape_mid(x)), min(f_high, shape_high(x)))
        top = top + x * y
        bottom = bottom + y
    if bottom == 0:
        return None
    return top / bottom


# ---------------- CRUISE CONTROL ----------------

def speed_low(s):
    if s <= 50:
        return 1.0
    if s <= 70:
        return (70 - s) / 20
    return 0.0


def speed_medium(s):
    if s <= 50:
        return 0.0
    if s <= 80:
        return (s - 50) / 30
    if s <= 100:
        return (100 - s) / 20
    return 0.0


def speed_high(s):
    if s <= 80:
        return 0.0
    if s <= 100:
        return (s - 80) / 20
    return 1.0


def traffic_low(t):
    return tri(t, 0, 0, 50)


def traffic_medium(t):
    return tri(t, 100 / 3, 50, 200 / 3)


def traffic_high(t):
    if t <= 60:
        return 0.0
    if t <= 80:
        return (t - 60) / 20
    return 1.0


def road_bad(r):
    return 1.0 if r == 1 else 0.0


def road_normal(r):
    return 1.0 if r == 2 else 0.0


def road_good(r):
    return 1.0 if r == 3 else 0.0


def dist_close(d):
    if d <= 20:
        return 1.0
    if d <= 40:
        return (40 - d) / 20
    return 0.0


def dist_medium(d):
    return tri(d, 20, 50, 80)


def dist_far(d):
    return tri(d, 60, 100, 100)


def out_low(x):
    return tri(x, 30, 30, 60)


def out_mid(x):
    return tri(x, 40, 60, 80)


def out_high(x):
    return tri(x, 60, 90, 90)


def cruise_9_rules(speed, traffic, road, dist):
    r1 = min(traffic_high(traffic), dist_close(dist))
    r2 = min(speed_high(speed), road_good(road), dist_far(dist))
    r3 = min(speed_medium(speed), traffic_medium(traffic))
    r4 = road_bad(road)
    r5 = dist_close(dist)
    r6 = min(traffic_low(traffic), dist_far(dist))
    r7 = min(speed_low(speed), traffic_low(traffic))
    r8 = min(traffic_medium(traffic), dist_medium(dist))
    r9 = min(speed_high(speed), traffic_medium(traffic), road_normal(road))

    slow = max(r1, r4, r5)
    normal = max(r3, r7, r8, r9)
    fast = max(r2, r6)

    result = centroid(30, 90, slow, normal, fast, 60000, out_low, out_mid, out_high)
    if result is None:
        result = 60.0
    return [r1, r2, r3, r4, r5, r6, r7, r8, r9], slow, normal, fast, result


def cruise_3_rules(speed, traffic, road, dist):
    r1 = min(traffic_high(traffic), dist_close(dist))
    r2 = min(speed_high(speed), road_good(road), dist_far(dist))
    r3 = min(speed_medium(speed), traffic_medium(traffic))

    result = centroid(30, 90, r1, r3, r2, 60000, out_low, out_mid, out_high)
    if result is None:
        result = 60.0
    return result


def wa_traffic_medium(t):
    if t <= 30:
        return 0.0
    if t <= 60:
        return (t - 30) / 30
    if t <= 80:
        return (80 - t) / 20
    return 0.0


def wa_dist_far(d):
    if d <= 60:
        return 0.0
    if d <= 80:
        return (d - 60) / 20
    return 1.0


def cruise_weighted(speed, traffic, road, dist):
    r1 = min(traffic_high(traffic), dist_close(dist))
    r2 = min(speed_high(speed), road_good(road), wa_dist_far(dist))
    r3 = min(speed_medium(speed), wa_traffic_medium(traffic))

    total = r1 + r2 + r3
    if total == 0:
        return 60.0
    return (r1 * 30 + r3 * 60 + r2 * 90) / total


# ---------------- SMART WASHING MACHINE ----------------

def cloth_delicate(x):
    return tri(x, 1, 1, 2)


def cloth_normal(x):
    return tri(x, 1, 2, 3)


def cloth_heavy(x):
    return tri(x, 2, 3, 3)


def load_small(x):
    return tri(x, 0, 0, 7.5)


def load_medium(x):
    return tri(x, 0, 7.5, 15)


def load_large(x):
    return tri(x, 7.5, 15, 15)


def dirt_low(x):
    return tri(x, 0, 0, 5)


def dirt_medium(x):
    return tri(x, 0, 5, 10)


def dirt_high(x):
    return tri(x, 5, 10, 10)


def water_soft(x):
    return tri(x, 0, 0, 250)


def water_normal(x):
    return tri(x, 0, 250, 500)


def water_hard(x):
    return tri(x, 250, 500, 500)


def gentle(x):
    return tri(x, 0, 0, 50)


def normal_wash(x):
    return tri(x, 0, 50, 100)


def strong(x):
    return tri(x, 50, 100, 100)


def washing(cloth, load, dirt, water):
    r1 = min(cloth_heavy(cloth), load_large(load), dirt_high(dirt))
    r2 = min(cloth_delicate(cloth), water_hard(water))
    r3 = min(cloth_normal(cloth), load_medium(load), dirt_medium(dirt))
    r4 = min(cloth_normal(cloth), load_large(load), dirt_high(dirt))
    r5 = min(cloth_delicate(cloth), dirt_low(dirt))
    r6 = min(cloth_heavy(cloth), dirt_medium(dirt))
    r7 = min(cloth_normal(cloth), water_hard(water))

    low = max(r2, r5)                  # gentle
    mid = max(r3, r6, r7)              # normal
    high = max(r1, r4)                 # strong

    result = centroid(0, 100, low, mid, high, 10000, gentle, normal_wash, strong)
    if result is None:
        result = 50.0
    return [r1, r2, r3, r4, r5, r6, r7], low, mid, high, result


# ---------------- MAIN ----------------

# cruise test values
SPEED = 100
TRAFFIC = 40
ROAD = 3
DIST = 70

# washing machine test values
CLOTH = 3
LOAD = 12
DIRT = 8
WATER = 400


def label(x):
    if x <= 34:
        return "Gentle"
    if x <= 67:
        return "Normal"
    return "Strong"


print("CRUISE CONTROL (speed 100, traffic 40, good road, distance 70)")
r, slow, normal, fast, final9 = cruise_9_rules(SPEED, TRAFFIC, ROAD, DIST)
print("  Rule strengths:", [round(v, 2) for v in r])
print("  Output Cruise Speed (9 rules, centroid): %.2f km/h" % final9)
print("  Output Cruise Speed (3 rules, centroid): %.2f km/h" % cruise_3_rules(SPEED, TRAFFIC, ROAD, DIST))
print("  Output Cruise Speed (3 rules, weighted average): %.2f km/h" % cruise_weighted(SPEED, TRAFFIC, ROAD, DIST))
print()
print("SMART WASHING MACHINE (heavy cloth, 12 kg, dirt 8, water 400 ppm)")
r, low, mid, high, wash = washing(CLOTH, LOAD, DIRT, WATER)
print("  Rule strengths:", [round(v, 2) for v in r])
print("  Washing intensity: %.2f %% (%s wash)" % (wash, label(wash)))
