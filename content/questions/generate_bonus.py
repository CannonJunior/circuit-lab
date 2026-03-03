"""
Bonus questions to push total above 200.
"""

import json
from pathlib import Path
from generate_questions import correct, wrong, build_question


def bonus_questions():
    """Generate bonus questions for underrepresented topics."""
    return [
        build_question(0, "What is Ohm's Law equation?", "2.2", 1,
            [correct("V = I × R", "Ohm's Law relates voltage, current, and resistance.",
                     "Can be rearranged: I=V/R or R=V/I"),
             wrong("V = I + R", "Don't add! V = I × R (multiply).", "Adding instead of multiplying"),
             wrong("V = I / R", "That's inverted. V = I × R.", "Inverting"),
             wrong("P = I × R", "That gives voltage, but the equation is V = IR, not P = IR.", "Wrong variable")],
            ["1. V = IR (voltage = current × resistance)",
             "2. I = V/R", "3. R = V/I"], "level_2_ohms_law"),

        build_question(0, "A 47kΩ resistor has 9.4V across it. What is the current?", "2.2", 3,
            [correct("0.2mA", "47kΩ=47000Ω. I=9.4/47000=0.0002A=0.2mA",
                     "Large resistance → very small current"),
             wrong("200mA", "Convert kΩ! I=9.4/47000=0.0002A=0.2mA.", "Not converting kΩ"),
             wrong("2mA", "I=9.4/47000=0.0002A=0.2mA, not 2mA.", "Off by 10x"),
             wrong("441.8A", "That's V×R. I=V/R=9.4/47000=0.2mA.", "Multiplying")],
            ["1. Convert: 47kΩ=47,000Ω", "2. I=V/R=9.4/47000=0.0002A=0.2mA"], "level_2_ohms_law"),

        build_question(0, "What resistance limits current to 1mA from a 3.3V source?", "2.3", 3,
            [correct("3,300Ω (3.3kΩ)", "1mA=0.001A. R=V/I=3.3/0.001=3300Ω=3.3kΩ",
                     "R = V/I"),
             wrong("3.3Ω", "Convert mA! R=3.3/0.001=3300Ω.", "Not converting mA"),
             wrong("330Ω", "R=3.3/0.001=3300Ω, not 330Ω.", "Off by 10x"),
             wrong("0.0003Ω", "That's I/V. R=V/I=3.3/0.001=3300Ω.", "Inverting")],
            ["1. Convert: 1mA=0.001A", "2. R=V/I=3.3/0.001=3300Ω=3.3kΩ"], "level_2_ohms_law"),

        build_question(0, "What is the current through a 25Ω resistor with 50V across it?", "2.2", 1,
            [correct("2A", "I=V/R=50/25=2A", "Simple division"),
             wrong("1250A", "That's V×R. I=V/R=50/25=2A.", "Multiplying"),
             wrong("0.5A", "That's R/V. I=V/R=50/25=2A.", "Inverting"),
             wrong("25A", "I=50/25=2A, not 25.", "Using wrong number")],
            ["1. I=V/R=50/25=2A"], "level_2_ohms_law"),

        build_question(0, "Convert 3.3V to millivolts.", "2.4", 1,
            [correct("3,300mV", "3.3V × 1000 = 3,300mV", "V to mV: multiply by 1000"),
             wrong("0.0033mV", "Multiply, don't divide! 3.3 × 1000 = 3,300mV.", "Dividing"),
             wrong("330mV", "Off by 10x. 3.3 × 1000 = 3,300mV.", "Wrong power"),
             wrong("33mV", "3.3 × 1000 = 3,300mV, not 33.", "Off by 100x")],
            ["1. V to mV: multiply by 1000", "2. 3.3 × 1000 = 3,300mV"], "level_2_ohms_law"),

        build_question(0, "A 60W light bulb runs on 120V. What is its resistance?", "2.3", 3,
            [correct("240Ω", "P=V²/R → R=V²/P = 14400/60 = 240Ω", "Use power and voltage to find R"),
             wrong("2Ω", "That uses P/V. R=V²/P=14400/60=240Ω.", "Wrong rearrangement"),
             wrong("7200Ω", "That's V×P. R=V²/P=14400/60=240Ω.", "Wrong formula"),
             wrong("0.5Ω", "First find I=P/V=0.5A, then R=V/I=120/0.5=240Ω.", "Confusing I with R")],
            ["1. From P=V²/R: R=V²/P", "2. R=120²/60=14400/60=240Ω"], "level_2_ohms_law"),

        build_question(0, "How much power does a 9V battery deliver to a 3Ω load?", "3.3", 2,
            [correct("27W", "P=V²/R=81/3=27W", "V²/R"),
             wrong("3W", "That's V/R (current). P=V²/R=81/3=27W.", "Not squaring V"),
             wrong("81W", "That's V². Divide by R: 81/3=27W.", "Forgot to divide"),
             wrong("243W", "That's V²×R. P=V²/R=81/3=27W.", "Multiplying instead of dividing")],
            ["1. P=V²/R=9²/3=81/3=27W"], "level_3_power"),

        build_question(0, "An electric kettle draws 10A from a 240V outlet. What power does it use?", "3.1", 1,
            [correct("2,400W (2.4kW)", "P=VI=240×10=2400W=2.4kW", "P=V×I"),
             wrong("24W", "That's V/I. P=V×I=240×10=2400W.", "Dividing"),
             wrong("250W", "That's V+I. P=V×I=240×10=2400W.", "Adding"),
             wrong("24,000W", "P=240×10=2400W, not 24000.", "Off by 10x")],
            ["1. P=V×I=240×10=2400W=2.4kW"], "level_3_power"),

        build_question(0, "In a series circuit with 20V and total R=4Ω, what is the total power?", "4.4", 2,
            [correct("100W", "I=20/4=5A. P=VI=20×5=100W. Or P=V²/R=400/4=100W.",
                     "Use any power formula"),
             wrong("5W", "That's I. P=V×I=20×5=100W.", "Confusing I with P"),
             wrong("80W", "P=V²/R=400/4=100W, not 20×4.", "Wrong formula"),
             wrong("24W", "P=20²/4=100W.", "Arithmetic error")],
            ["1. I=V/R=20/4=5A", "2. P=V×I=20×5=100W"], "level_4_series_circuits"),

        build_question(0, "Which has LESS total resistance: 10Ω and 20Ω in series, or in parallel?", "5.3", 2,
            [correct("Parallel (≈6.67Ω) is less than series (30Ω)",
                     "Series: 10+20=30Ω. Parallel: (10×20)/30≈6.67Ω. Parallel is always less.",
                     "Parallel R is always less than the smallest individual R"),
             wrong("Series has less resistance", "Series adds R. Parallel always gives less total R.", "Opposite"),
             wrong("They are equal", "Series=30Ω, Parallel≈6.67Ω. Very different!", "Incorrect"),
             wrong("Cannot compare", "We can: series R is always more than parallel R.", "Wrong")],
            ["1. Series: 10+20=30Ω", "2. Parallel: (10×20)/30≈6.67Ω",
             "3. Parallel is ALWAYS less than series"], "level_5_parallel_circuits"),

        build_question(0, "What color represents the digit 0 in resistor color codes?", "6.1", 1,
            [correct("Black", "Black = 0 in the resistor color code.", "Black = 0 (zero)"),
             wrong("Brown", "Brown = 1, not 0. Black = 0.", "Off by one"),
             wrong("White", "White = 9. Black = 0.", "Wrong end of scale"),
             wrong("Red", "Red = 2. Black = 0.", "Wrong color")],
            ["1. Black=0, Brown=1, Red=2, Orange=3, Yellow=4",
             "2. Green=5, Blue=6, Violet=7, Grey=8, White=9"], "level_6_components"),

        build_question(0, "What is the color code for a 4.7kΩ (4,700Ω) resistor?", "6.1", 3,
            [correct("Yellow-Violet-Red", "4.7kΩ=4700Ω=47×100. Yellow=4, Violet=7, Red=×100.",
                     "47 × 100 = 4,700"),
             wrong("Yellow-Violet-Orange", "Orange=×1000. That gives 47kΩ, not 4.7kΩ.", "One multiplier too high"),
             wrong("Yellow-Violet-Brown", "Brown=×10. That gives 470Ω, not 4.7kΩ.", "One multiplier too low"),
             wrong("Red-Violet-Yellow", "Red=2, not 4. Yellow-Violet-Red gives 4.7kΩ.", "Wrong first digit")],
            ["1. 4,700Ω = 47 × 100",
             "2. Yellow=4, Violet=7, Red=×100"], "level_6_components"),

        build_question(0, "How does adding a resistor in series affect the total current in the circuit?", "4.1", 2,
            [correct("Total current decreases", "More resistance = less current (I=V/R, R increased).",
                     "Series R increases total R, reducing I"),
             wrong("Total current increases", "More R → less I. Current decreases.", "Opposite"),
             wrong("Total current stays the same", "Adding R changes total R, which changes I.", "Wrong"),
             wrong("Current doubles", "Adding R reduces current, it doesn't increase it.", "Wrong direction")],
            ["1. Adding series R increases R_total",
             "2. I=V/R: more R → less I",
             "3. Current decreases"], "level_4_series_circuits"),

        build_question(0, "What is the key difference between an ammeter and a voltmeter?", "9.1", 1,
            [correct("Ammeter measures current (series); voltmeter measures voltage (parallel)",
                     "Ammeters have low internal R (series). Voltmeters have high internal R (parallel).",
                     "Wrong connection can damage the meter or circuit"),
             wrong("They measure the same thing differently", "They measure different quantities entirely.", "Wrong"),
             wrong("Ammeter is for AC, voltmeter for DC", "Both can measure AC or DC depending on the setting.", "Wrong distinction"),
             wrong("There's no difference", "They measure fundamentally different quantities.", "Incorrect")],
            ["1. Ammeter: measures current, connects in SERIES",
             "2. Voltmeter: measures voltage, connects in PARALLEL"], "level_9_lab"),

        build_question(0, "A capacitor blocks:", "6.2", 2,
            [correct("DC current (after initial charging)", "Once fully charged, no more DC current flows through a capacitor.",
                     "AC passes through; DC is blocked after transient"),
             wrong("AC current", "Capacitors PASS AC signals. They block DC.", "Opposite"),
             wrong("All current", "AC passes through. Only steady DC is blocked.", "Too broad"),
             wrong("Nothing - all current passes", "DC is blocked once the capacitor charges up.", "Wrong")],
            ["1. Capacitors block DC (act as open circuit)",
             "2. Capacitors pass AC (impedance decreases with frequency)",
             "3. Higher frequency → easier to pass through"], "level_6_components"),

        build_question(0, "Two 12V batteries in series provide what total voltage?", "1.1", 2,
            [correct("24V", "Series batteries: voltages add. 12+12=24V.",
                     "Series batteries: + of one connects to - of next"),
             wrong("12V", "In series, voltages ADD: 12+12=24V.", "Not adding"),
             wrong("6V", "Voltages add in series, they don't average: 12+12=24V.", "Averaging"),
             wrong("144V", "Don't multiply! Series batteries add: 12+12=24V.", "Multiplying")],
            ["1. Batteries in series: voltages add",
             "2. 12V + 12V = 24V"], "level_1_big_three"),

        build_question(0, "What is the total R of 100Ω, 200Ω, 300Ω in series?", "4.3", 1,
            [correct("600Ω", "Series: just add them. 100+200+300=600Ω.", "Simply add all values"),
             wrong("54.5Ω", "That's parallel. Series: 100+200+300=600Ω.", "Wrong formula"),
             wrong("200Ω", "That's the average. Add them: 100+200+300=600Ω.", "Averaging"),
             wrong("6,000,000Ω", "Don't multiply! Add: 100+200+300=600Ω.", "Multiplying")],
            ["1. Series: R_total = R1+R2+R3", "2. R_total = 100+200+300 = 600Ω"], "level_4_series_circuits"),

        build_question(0, "Four 100Ω resistors in parallel: what is the total resistance?", "5.3", 2,
            [correct("25Ω", "R_total=R/n=100/4=25Ω", "Equal R parallel: R/n"),
             wrong("400Ω", "That's series. Parallel: 100/4=25Ω.", "Series formula"),
             wrong("100Ω", "Four in parallel = 100/4=25Ω.", "Not dividing"),
             wrong("0.04Ω", "That's 1/R_total. Answer is 25Ω.", "Not inverting back")],
            ["1. Equal parallel R: R_total = R/n = 100/4 = 25Ω"], "level_5_parallel_circuits"),
    ]


def main():
    """Add bonus questions to reach 200+."""
    base_path = Path(__file__).parent / "sample_questions.json"

    with open(base_path, "r") as f:
        data = json.load(f)

    existing = data["questions"]
    max_id = max(q["id"] for q in existing)

    batch = bonus_questions()
    for i, q in enumerate(batch, start=max_id + 1):
        q["id"] = i

    all_questions = existing + batch
    data["questions"] = all_questions

    with open(base_path, "w") as f:
        json.dump(data, f, indent=2)

    topic_counts = {}
    for q in all_questions:
        tid = q["topic_id"]
        topic_counts[tid] = topic_counts.get(tid, 0) + 1

    print(f"\nTotal questions: {len(all_questions)}\n")
    for tid in sorted(topic_counts.keys()):
        print(f"  {tid}: {topic_counts[tid]}")


if __name__ == "__main__":
    main()
