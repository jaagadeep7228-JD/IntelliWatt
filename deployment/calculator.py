
import math
import re


def extract_numbers(question):
    return [
        float(x)
        for x in re.findall(r"(?<![A-Za-z])\d+(?:\.\d+)?", question)
    ]


def calculate(question):
    q = question.lower()
    nums = extract_numbers(question)

    # 1. Rotor frequency — check before slip
    if "rotor frequency" in q and len(nums) >= 2:
        frequency, slip = nums[:2]
        if slip > 1:
            slip /= 100
        return f"Rotor frequency = {frequency * slip:.2f} Hz"

    # 2. Slip — check before synchronous speed
    if "slip" in q and len(nums) >= 2:
        ns, nr = nums[:2]
        if ns == 0:
            return "Error: Synchronous speed cannot be zero."
        slip = (ns - nr) / ns * 100
        return f"Percentage slip = {slip:.2f}%"

    # 3. Synchronous speed
    if "synchronous speed" in q and len(nums) >= 2:
        frequency, poles = nums[:2]
        if poles == 0:
            return "Error: Number of poles cannot be zero."
        return f"Synchronous speed = {120 * frequency / poles:.2f} RPM"

    # 4. Transformer secondary voltage
    if ("transformer" in q or "secondary voltage" in q) and len(nums) >= 3:
        v1, n1, n2 = nums[:3]
        if n1 == 0:
            return "Error: Primary turns cannot be zero."
        return f"Secondary voltage = {v1 * n2 / n1:.2f} V"

    # 5. Efficiency
    if "efficiency" in q and len(nums) >= 2:
        output, input_power = nums[:2]
        if input_power == 0:
            return "Error: Input power cannot be zero."
        return f"Efficiency = {output / input_power * 100:.2f}%"

    # 6. Three-phase current
    if ("current" in q or "calculate current" in q) and "three" in q and len(nums) >= 3:
        power, voltage, pf = nums[:3]
        if voltage == 0 or pf == 0:
            return "Error: Voltage and power factor must be non-zero."
        current = power / (math.sqrt(3) * voltage * pf)
        return f"Three-phase current = {current:.2f} A"

    # 7. Three-phase power
    if ("three-phase power" in q or "3-phase power" in q) and len(nums) >= 3:
        voltage, current, pf = nums[:3]
        power = math.sqrt(3) * voltage * current * pf
        return f"Three-phase power = {power:.2f} W"

    # 8. Ohm's law
    if "ohm" in q and len(nums) >= 2:
        current, resistance = nums[:2]
        return f"Voltage = {current * resistance:.2f} V"

    # 9. Electrical power
    if "power" in q and len(nums) >= 2:
        voltage, current = nums[:2]
        return f"Electrical power = {voltage * current:.2f} W"

    return None


print("INTELLIWATT CALCULATOR UPDATED")
