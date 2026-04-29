# Densities in g/cm^3
MATERIALS = {
    'gold': 19.3,
    'copper': 8.96,
    'wood': 0.6,
    'ice': 0.92
}

# Densities of fluids in g/cm^3
WATER_DENSITY = 1.0
ALCOHOL_DENSITY = 0.789

def analyze_object(mass, volume, fluid_density):
    object_density = mass / volume

    if object_density > fluid_density:
        return "sinks", 100
    elif object_density == fluid_density:
        return "neutrally buoyant", 100
    else:
        submerged_volume_percent = (object_density / fluid_density) * 100
        return "floats", submerged_volume_percent

def test_materials(fluid_density):
    print(f"\nUsing fluid density = {fluid_density} g/cm³")
    for material, density in MATERIALS.items():
        mass = density * 1  # assume volume = 1 cm³
        status, percent = analyze_object(mass, 1, fluid_density)
        print(f"{material.title()} => {status}, Submerged Volume: {percent:.2f}%")

# Custom object test
mass = float(input("Enter mass of the object (g): "))
volume = float(input("Enter volume of the object (cm³): "))
fluid_density = float(input("Enter density of the fluid (g/cm³): "))

status, submerged = analyze_object(mass, volume, fluid_density)
print(f"\nResult: The object {status}. Submerged Volume: {submerged:.2f}%")

# Part (c & d): Using water
test_materials(WATER_DENSITY)

# Part (e): Using alcohol
test_materials(ALCOHOL_DENSITY)
