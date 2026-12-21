PSI_TO_BAR = 14.5038


def get_status(pressure_psi: float, low: float, high: float) -> str:
    if pressure_psi < low:
        return "Low"
    if pressure_psi > high:
        return "High"
    return "Good"


def tire_status(pressures_psi: list[float], range_bar: list[float]) -> list[str]:
    return [get_status(pressure_psi, range_bar[0] * PSI_TO_BAR, range_bar[1] * PSI_TO_BAR) for pressure_psi in
            pressures_psi]
