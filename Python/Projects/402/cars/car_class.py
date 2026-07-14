class Car:
    def __init__(self, make, model, engine, displacement, configuration, power_kw, torque_nm,
                 drive_type, transmission, top_speed_kmh, zero_to_100_s, weight_kg=None):
        self.make = make
        self.model = model
        self.engine = engine
        self.displacement = displacement
        self.configuration = configuration
        self.power_kw = power_kw
        self.torque_nm = torque_nm
        self.drive_type = drive_type
        self.transmission = transmission
        self.top_speed_kmh = top_speed_kmh
        self.zero_to_100_s = zero_to_100_s
        self.weight_kg = weight_kg

    def show_specs(self):
        print(f"--- {self.make} {self.model} ---")
        print(f"Engine: {self.engine}")
        print(f"Displacement: {self.displacement} L")
        print(f"Configuration: {self.configuration}")
        print(f"Power: {self.power_kw} kW")
        print(f"Torque: {self.torque_nm} Nm")
        print(f"Drive type: {self.drive_type}")
        print(f"Transmission: {self.transmission}")
        print(f"Top speed: {self.top_speed_kmh} km/h")
        print(f"0–100 km/h: {self.zero_to_100_s} seconds")
        # print weight only if provided
        if self.weight_kg is not None:
            print(f"Weight: {self.weight_kg} kg")
        print()

    def power_to_weight(self):
        # Return power (kW) divided by weight (kg).
        # If weight is missing or zero, return NaN so the caller can detect missing data.
        try:
            if self.weight_kg is None or self.weight_kg == 0:
                return float('nan')
            return float(self.power_kw) / float(self.weight_kg)
        except Exception:
            return float('nan')
