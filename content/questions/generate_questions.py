"""
Generate comprehensive question bank for Circuit Lab.

Creates 200+ questions covering all topics in the taxonomy.
Run this script to regenerate sample_questions.json.
"""

import json
from pathlib import Path


def build_question(
    qid, text, topic_id, difficulty, answers, steps, lesson_ref=None
):
    """
    Build a question dict.

    Args:
        qid (int): Question ID.
        text (str): Question text.
        topic_id (str): Topic identifier.
        difficulty (int): Difficulty 1-5.
        answers (list): Answer options.
        steps (list): Solution steps.
        lesson_ref (str): Optional lesson reference.

    Returns:
        dict: Question dictionary.
    """
    return {
        "id": qid,
        "question_text": text,
        "question_type": "multiple_choice",
        "topic_id": topic_id,
        "difficulty": difficulty,
        "answers": answers,
        "solution_steps": steps,
        "lesson_reference": lesson_ref,
    }


def correct(text, explanation, teaching_point=""):
    """Build a correct answer option."""
    ans = {"text": text, "correct": True, "explanation": explanation}
    if teaching_point:
        ans["teaching_point"] = teaching_point
    return ans


def wrong(text, explanation, common_mistake=""):
    """Build an incorrect answer option."""
    ans = {"text": text, "correct": False, "explanation": explanation}
    if common_mistake:
        ans["common_mistake"] = common_mistake
    return ans


def topic_1_fundamentals():
    """Generate questions for Topic 1: Fundamentals."""
    questions = []
    q = len(questions) + 1

    # 1.1 Voltage concepts
    questions.append(build_question(
        q, "What is voltage?", "1.1", 1,
        [correct("The electrical potential difference between two points",
                 "Voltage is the 'push' that drives electrons through a circuit.",
                 "Think of voltage like water pressure in a pipe"),
         wrong("The flow of electrons through a conductor",
               "That describes current (measured in amps), not voltage.",
               "Confusing voltage with current"),
         wrong("The opposition to current flow",
               "That describes resistance (measured in ohms), not voltage.",
               "Confusing voltage with resistance"),
         wrong("The rate of energy transfer",
               "That describes power (measured in watts), not voltage.",
               "Confusing voltage with power")],
        ["1. Voltage = electrical potential difference",
         "2. Unit: Volts (V)",
         "3. Think of it as 'electrical pressure'",
         "4. Measured ACROSS components (in parallel)"],
        "level_1_big_three"))
    q += 1

    questions.append(build_question(
        q, "What is the unit of voltage?", "1.1", 1,
        [correct("Volts (V)", "Voltage is measured in volts, named after Alessandro Volta.",
                 "V for Voltage, V for Volts"),
         wrong("Amps (A)", "Amps measure current, not voltage.", "Mixing up voltage and current units"),
         wrong("Ohms (Ω)", "Ohms measure resistance, not voltage.", "Mixing up voltage and resistance units"),
         wrong("Watts (W)", "Watts measure power, not voltage.", "Mixing up voltage and power units")],
        ["1. Voltage is measured in Volts (V)", "2. Named after Alessandro Volta",
         "3. Common prefixes: mV (millivolts), kV (kilovolts)"],
        "level_1_big_three"))
    q += 1

    questions.append(build_question(
        q, "How is voltage measured in a circuit?", "1.1", 2,
        [correct("In parallel across the component using a voltmeter",
                 "Voltmeters must be connected in parallel to measure the potential difference across a component.",
                 "Voltmeter = parallel, Ammeter = series"),
         wrong("In series with the component using a voltmeter",
               "That's how you measure current with an ammeter. Voltmeters go in parallel.",
               "Confusing voltmeter and ammeter connections"),
         wrong("By disconnecting the component and measuring it alone",
               "You measure voltage while the circuit is operating, not disconnected.",
               "Thinking the circuit must be broken"),
         wrong("It cannot be measured directly",
               "Voltage is easily measured with a voltmeter or multimeter.",
               "Incorrect assumption")],
        ["1. Use a voltmeter or multimeter set to V",
         "2. Connect voltmeter in PARALLEL across the component",
         "3. Do NOT break the circuit to measure voltage",
         "4. Read the display for the voltage value"],
        "level_1_big_three"))
    q += 1

    questions.append(build_question(
        q, "A 9V battery has its positive terminal at 9V. What is the voltage at its negative terminal?",
        "1.1", 2,
        [correct("0V (ground reference)", "The negative terminal is the reference point (0V). The 9V rating means there's a 9V difference between terminals.",
                 "Voltage is always a DIFFERENCE between two points"),
         wrong("9V", "Both terminals can't be at the same potential - there would be no voltage difference.", "Ignoring that voltage is a difference"),
         wrong("-9V", "The negative terminal is 0V (reference). The 9V difference is measured from negative to positive.", "Sign confusion"),
         wrong("4.5V", "That would be the midpoint. The negative terminal is the 0V reference.", "Averaging the terminals")],
        ["1. Voltage is a DIFFERENCE between two points",
         "2. Negative terminal = reference (0V)",
         "3. Positive terminal = 9V above reference",
         "4. Potential difference = 9V - 0V = 9V"],
        "level_1_big_three"))
    q += 1

    questions.append(build_question(
        q, "Which water analogy best represents voltage?",
        "1.1", 1,
        [correct("Water pressure", "Voltage is like water pressure - it's the force that pushes electrons through the circuit.",
                 "Higher voltage = more 'push' = more current (for same resistance)"),
         wrong("Water flow rate", "Flow rate is analogous to current (amps), not voltage.", "Confusing voltage with current analogy"),
         wrong("Pipe diameter", "Pipe diameter is analogous to the inverse of resistance.", "Confusing voltage with resistance analogy"),
         wrong("Amount of water", "Amount of water is analogous to charge (coulombs), not voltage.", "Confusing voltage with charge analogy")],
        ["1. Voltage ~ Water pressure",
         "2. Current ~ Water flow rate",
         "3. Resistance ~ Narrow pipe (opposition to flow)",
         "4. Higher pressure = more flow (higher V = more I)"],
        "level_1_big_three"))
    q += 1

    # 1.2 Current concepts
    questions.append(build_question(
        q, "What is electric current?", "1.2", 1,
        [correct("The flow of electric charge through a conductor",
                 "Current is the rate at which charge flows past a point in a circuit.",
                 "Current (I) is measured in Amperes (A)"),
         wrong("The force that pushes electrons", "That describes voltage, not current.", "Confusing current with voltage"),
         wrong("The energy stored in a battery", "That describes energy or charge capacity, not current.", "Confusing current with energy"),
         wrong("The resistance of a wire", "Resistance opposes current; it's not current itself.", "Confusing current with resistance")],
        ["1. Current = flow of electric charge",
         "2. Symbol: I (from French 'intensité')",
         "3. Unit: Amperes (A)",
         "4. Measured in SERIES with an ammeter"],
        "level_1_big_three"))
    q += 1

    questions.append(build_question(
        q, "What direction does conventional current flow?", "1.2", 2,
        [correct("From positive to negative terminal",
                 "Conventional current flows from + to -. This was defined before electron flow was understood.",
                 "Conventional current: + to -. Electron flow: - to +"),
         wrong("From negative to positive terminal",
               "That's electron flow, not conventional current. Most circuit analysis uses conventional current (+ to -).",
               "Confusing electron flow with conventional current"),
         wrong("In both directions simultaneously",
               "Current flows in one direction in DC circuits.",
               "Confusing DC with AC concepts"),
         wrong("It doesn't matter",
               "Direction matters for circuit analysis and component polarity.",
               "Dismissing current direction")],
        ["1. Conventional current: positive to negative (+ → −)",
         "2. Electron flow: negative to positive (− → +)",
         "3. Most textbooks and circuit analysis use conventional current",
         "4. Both descriptions are valid; just be consistent!"],
        "level_1_big_three"))
    q += 1

    questions.append(build_question(
        q, "How is current measured in a circuit?", "1.2", 2,
        [correct("In series using an ammeter",
                 "An ammeter must be placed in series so that all current flows through it.",
                 "Ammeter = series (break the circuit to insert it)"),
         wrong("In parallel using an ammeter",
               "Connecting an ammeter in parallel creates a short circuit! Ammeters go in series.",
               "Connecting ammeter in parallel (dangerous!)"),
         wrong("By touching the probe to the wire",
               "You must break the circuit and insert the ammeter in series.",
               "Not understanding series measurement"),
         wrong("In parallel using a voltmeter",
               "A voltmeter measures voltage in parallel, not current in series.",
               "Confusing ammeter and voltmeter")],
        ["1. Use an ammeter or multimeter set to A",
         "2. Break the circuit at the measurement point",
         "3. Insert ammeter IN SERIES",
         "4. All current must flow through the ammeter"],
        "level_1_big_three"))
    q += 1

    # 1.3 Resistance concepts
    questions.append(build_question(
        q, "What is electrical resistance?", "1.3", 1,
        [correct("Opposition to the flow of electric current",
                 "Resistance impedes current flow, converting electrical energy to heat.",
                 "Higher resistance = less current for the same voltage"),
         wrong("The flow of electrons", "That's current, not resistance.", "Confusing resistance with current"),
         wrong("Stored electrical energy", "That's related to capacitance or battery charge, not resistance.", "Confusing resistance with energy storage"),
         wrong("The speed of electricity", "Resistance slows current but isn't speed itself.", "Confusing resistance with electron drift velocity")],
        ["1. Resistance = opposition to current flow",
         "2. Symbol: R",
         "3. Unit: Ohms (Ω)",
         "4. Resistors convert electrical energy to heat"],
        "level_1_big_three"))
    q += 1

    questions.append(build_question(
        q, "Which factor does NOT affect the resistance of a wire?", "1.3", 3,
        [correct("The voltage applied across it",
                 "For a standard ohmic resistor, resistance is a physical property that doesn't change with applied voltage.",
                 "R depends on length, area, and material - NOT on voltage"),
         wrong("The length of the wire",
               "Longer wire = more resistance. R is proportional to length.",
               "Length does affect resistance"),
         wrong("The cross-sectional area",
               "Thinner wire = more resistance. R is inversely proportional to area.",
               "Area does affect resistance"),
         wrong("The material of the wire",
               "Different materials have different resistivities (copper vs. iron).",
               "Material does affect resistance")],
        ["1. R = ρ × L / A",
         "2. ρ (rho) = resistivity of material",
         "3. L = length (longer = more resistance)",
         "4. A = cross-sectional area (thinner = more resistance)",
         "5. Voltage does NOT change resistance in ohmic materials"],
        "level_1_big_three"))
    q += 1

    # 1.4 Circuit symbols
    questions.append(build_question(
        q, "What circuit symbol represents a battery?", "1.4", 1,
        [correct("Two parallel lines, one longer than the other",
                 "Battery symbol: long line (+) and short line (-). Multiple cells shown as repeated pairs.",
                 "Longer line = positive terminal"),
         wrong("A zigzag line", "That's a resistor symbol.", "Confusing battery with resistor"),
         wrong("A circle with an X inside", "That's a lamp/light bulb symbol.", "Confusing battery with lamp"),
         wrong("An arrow inside a circle", "That's a current source or ammeter symbol.", "Confusing battery with meter")],
        ["1. Battery: two parallel lines (long=+, short=-)",
         "2. Multiple cells: repeated line pairs",
         "3. Long line = positive (+) terminal",
         "4. Short line = negative (-) terminal"],
        "level_1_big_three"))
    q += 1

    questions.append(build_question(
        q, "What does a zigzag line represent in a circuit diagram?", "1.4", 1,
        [correct("A resistor", "The zigzag (or rectangular box in IEC standard) represents a resistor.",
                 "US standard: zigzag. International: rectangle"),
         wrong("A wire", "Wires are shown as straight lines, not zigzags.", "Confusing resistor with wire"),
         wrong("A capacitor", "Capacitors are shown as two parallel lines (sometimes one curved).", "Confusing resistor with capacitor"),
         wrong("A switch", "Switches are shown as a line with a gap or movable contact.", "Confusing resistor with switch")],
        ["1. Zigzag line = resistor (US standard)",
         "2. Rectangle = resistor (IEC/international standard)",
         "3. Both symbols are widely used",
         "4. Value is written next to the symbol (e.g., 100Ω)"],
        "level_1_big_three"))
    q += 1

    questions.append(build_question(
        q, "Which symbol represents an open switch in a circuit diagram?", "1.4", 2,
        [correct("A line with a gap and a movable contact",
                 "An open switch has a break in the circuit path, preventing current flow.",
                 "Open switch = circuit broken = no current flows"),
         wrong("Two parallel lines connected by a line",
               "That resembles a closed switch or a different component.",
               "Confusing open and closed switch"),
         wrong("A circle with a line through it",
               "That's not a standard switch symbol.",
               "Using non-standard symbols"),
         wrong("A solid line connecting two points",
               "A solid line is just a wire. A switch must show it can open/close.",
               "Confusing wire with switch")],
        ["1. Open switch: line with gap (circuit broken)",
         "2. Closed switch: connected line (circuit complete)",
         "3. Open = OFF = no current",
         "4. Closed = ON = current flows"],
        "level_1_big_three"))
    q += 1

    questions.append(build_question(
        q, "What does a circle with 'A' inside represent in a circuit diagram?", "1.4", 1,
        [correct("An ammeter", "A circle with 'A' indicates an ammeter, which measures current.",
                 "A = ammeter (current). V = voltmeter (voltage)."),
         wrong("An atom", "Circuit diagrams use standard electrical symbols, not chemistry symbols.", "Non-electrical interpretation"),
         wrong("An amplifier", "Amplifiers use a triangle symbol, not a circle with A.", "Confusing with amplifier"),
         wrong("An AC source", "AC sources typically use a circle with a sine wave inside.", "Confusing with AC source")],
        ["1. Circle with A = ammeter (measures current)",
         "2. Circle with V = voltmeter (measures voltage)",
         "3. Ammeter connects in SERIES",
         "4. Voltmeter connects in PARALLEL"],
        "level_1_big_three"))
    q += 1

    return questions


def topic_2_ohms_law():
    """Generate questions for Topic 2: Ohm's Law."""
    questions = []

    # 2.1 Solve for V
    questions.extend([
        build_question(0, "What is the voltage across a 4Ω resistor carrying 3A?", "2.1", 2,
            [correct("12V", "V = IR = 3A × 4Ω = 12V", "V = I × R"),
             wrong("0.75V", "That's I/R, not I×R. Use V = IR = 3×4 = 12V.", "Dividing instead of multiplying"),
             wrong("7V", "That's I+R. Use multiplication: V = IR = 3×4 = 12V.", "Adding instead of multiplying"),
             wrong("1.33V", "That's R/I. Use V = IR = 3×4 = 12V.", "Inverting the formula")],
            ["1. Given: I=3A, R=4Ω", "2. Find: V", "3. Formula: V = IR",
             "4. V = 3A × 4Ω = 12V"], "level_2_ohms_law"),

        build_question(0, "A 100Ω resistor has 0.5A flowing through it. What is the voltage drop?", "2.1", 2,
            [correct("50V", "V = IR = 0.5A × 100Ω = 50V", "Voltage DROP means the voltage across the resistor"),
             wrong("200V", "That's R/I = 100/0.5. Use V = IR = 0.5 × 100 = 50V.", "Dividing R by I"),
             wrong("100.5V", "That's R+I. Use multiplication: V = IR = 0.5 × 100 = 50V.", "Adding instead of multiplying"),
             wrong("0.005V", "That's I/R = 0.5/100. Use V = IR = 0.5 × 100 = 50V.", "Dividing I by R")],
            ["1. Given: I=0.5A, R=100Ω", "2. Find: V",
             "3. V = IR = 0.5 × 100 = 50V"], "level_2_ohms_law"),

        build_question(0, "If 250mA flows through a 20Ω resistor, what is the voltage?", "2.1", 3,
            [correct("5V", "First convert: 250mA = 0.25A. Then V = IR = 0.25A × 20Ω = 5V",
                     "Always convert mA to A before calculating: divide by 1000"),
             wrong("5000V", "You forgot to convert mA to A. 250mA = 0.25A, so V = 0.25 × 20 = 5V.", "Forgetting to convert mA to A"),
             wrong("0.08V", "That's R/I using mA. Convert first: 250mA = 0.25A, V = 0.25 × 20 = 5V.", "Unit conversion error"),
             wrong("12.5V", "Check your math. 250mA = 0.25A, V = 0.25 × 20 = 5V.", "Arithmetic error")],
            ["1. Convert units: 250mA ÷ 1000 = 0.25A",
             "2. V = IR = 0.25A × 20Ω = 5V"], "level_2_ohms_law"),

        build_question(0, "A 1.5kΩ resistor carries 10mA. Find the voltage.", "2.1", 3,
            [correct("15V", "Convert: 1.5kΩ = 1500Ω, 10mA = 0.01A. V = 0.01 × 1500 = 15V",
                     "Convert kΩ to Ω (×1000) and mA to A (÷1000)"),
             wrong("0.015V", "Unit conversion error. 1.5kΩ = 1500Ω, 10mA = 0.01A. V = 0.01 × 1500 = 15V.", "Not converting kΩ"),
             wrong("15000V", "You may have multiplied mA×kΩ directly. Convert units first!", "Double unit error"),
             wrong("150V", "Check conversions. 1.5kΩ = 1500Ω, 10mA = 0.01A. V = 15V.", "Conversion off by factor of 10")],
            ["1. Convert: 1.5kΩ = 1500Ω, 10mA = 0.01A",
             "2. V = IR = 0.01A × 1500Ω = 15V"], "level_2_ohms_law"),

        build_question(0, "What voltage is needed to push 6A through a 2Ω resistor?", "2.1", 1,
            [correct("12V", "V = IR = 6A × 2Ω = 12V", "Simple multiplication"),
             wrong("3V", "That's R×I reversed division? V = IR = 6×2 = 12V.", "Incorrect calculation"),
             wrong("0.33V", "That's R/I. Use V = IR = 6×2 = 12V.", "Dividing instead of multiplying"),
             wrong("8V", "V = IR = 6×2 = 12V, not 8V.", "Arithmetic error")],
            ["1. Given: I=6A, R=2Ω", "2. V = IR = 6 × 2 = 12V"], "level_2_ohms_law"),
    ])

    # 2.2 Solve for I
    questions.extend([
        build_question(0, "What is the current through a 10Ω resistor with 5V across it?", "2.2", 2,
            [correct("0.5A", "I = V/R = 5V/10Ω = 0.5A", "I = V ÷ R"),
             wrong("2A", "That's R/V = 10/5. Use I = V/R = 5/10 = 0.5A.", "Inverting the division"),
             wrong("50A", "That's V×R. Use division: I = V/R = 5/10 = 0.5A.", "Multiplying instead of dividing"),
             wrong("0.05A", "Check your division. I = 5/10 = 0.5A, not 0.05A.", "Decimal place error")],
            ["1. Given: V=5V, R=10Ω", "2. I = V/R = 5/10 = 0.5A"], "level_2_ohms_law"),

        build_question(0, "A 12V battery is connected to a 6Ω resistor. What current flows?", "2.2", 2,
            [correct("2A", "I = V/R = 12V/6Ω = 2A", "Divide voltage by resistance"),
             wrong("72A", "That's V×R. Use I = V/R = 12/6 = 2A.", "Multiplying V×R"),
             wrong("0.5A", "That's R/V. Use I = V/R = 12/6 = 2A.", "Inverting division"),
             wrong("18A", "That's V+R. Use I = V/R = 12/6 = 2A.", "Adding instead of dividing")],
            ["1. Given: V=12V, R=6Ω", "2. I = V/R = 12/6 = 2A"], "level_2_ohms_law"),

        build_question(0, "How much current flows through a 470Ω resistor with 9V across it?", "2.2", 3,
            [correct("≈19.1mA", "I = V/R = 9/470 ≈ 0.0191A ≈ 19.1mA",
                     "Small resistor values give amps; large values give milliamps"),
             wrong("52.2A", "That's V×R/something. I = V/R = 9/470 ≈ 0.019A ≈ 19.1mA.", "Wrong operation"),
             wrong("≈191mA", "Decimal place error. I = 9/470 = 0.0191A = 19.1mA, not 191mA.", "Off by factor of 10"),
             wrong("≈1.91mA", "Decimal place error. I = 9/470 = 0.0191A = 19.1mA.", "Off by factor of 10")],
            ["1. I = V/R = 9V/470Ω = 0.01914A",
             "2. Convert: 0.01914A × 1000 = 19.14mA"], "level_2_ohms_law"),

        build_question(0, "What current flows through a 1kΩ resistor with 5V applied?", "2.2", 2,
            [correct("5mA", "1kΩ = 1000Ω. I = V/R = 5/1000 = 0.005A = 5mA", "1kΩ = 1000Ω"),
             wrong("5A", "Forgot to convert kΩ! 1kΩ = 1000Ω. I = 5/1000 = 0.005A = 5mA.", "Not converting kΩ to Ω"),
             wrong("200A", "That's R/V with wrong units. I = 5V/1000Ω = 5mA.", "Wrong formula and units"),
             wrong("0.5mA", "I = 5/1000 = 0.005A = 5mA, not 0.5mA.", "Decimal error")],
            ["1. Convert: 1kΩ = 1000Ω",
             "2. I = V/R = 5/1000 = 0.005A = 5mA"], "level_2_ohms_law"),
    ])

    # 2.3 Solve for R
    questions.extend([
        build_question(0, "A circuit has a 9V battery and draws 3A. What is the total resistance?", "2.3", 2,
            [correct("3Ω", "R = V/I = 9V/3A = 3Ω", "R = V ÷ I"),
             wrong("27Ω", "That's V×I (which gives power). R = V/I = 9/3 = 3Ω.", "Multiplying V×I"),
             wrong("0.33Ω", "That's I/V. Use R = V/I = 9/3 = 3Ω.", "Inverting the division"),
             wrong("6Ω", "That's V-I. Use R = V/I = 9/3 = 3Ω.", "Subtracting instead of dividing")],
            ["1. Given: V=9V, I=3A", "2. R = V/I = 9/3 = 3Ω"], "level_2_ohms_law"),

        build_question(0, "What resistance is needed to limit current to 20mA with a 5V supply?", "2.3", 3,
            [correct("250Ω", "Convert: 20mA = 0.02A. R = V/I = 5/0.02 = 250Ω",
                     "This is a common LED current-limiting calculation"),
             wrong("0.004Ω", "You divided I/V. R = V/I = 5/0.02 = 250Ω.", "Inverting formula"),
             wrong("100Ω", "Check math. R = 5V/0.02A = 250Ω.", "Arithmetic error"),
             wrong("25Ω", "Decimal error. 20mA = 0.02A. R = 5/0.02 = 250Ω, not 25Ω.", "Unit conversion error")],
            ["1. Convert: 20mA = 0.02A",
             "2. R = V/I = 5V/0.02A = 250Ω"], "level_2_ohms_law"),

        build_question(0, "A 24V source pushes 8A through a resistor. What is its resistance?", "2.3", 1,
            [correct("3Ω", "R = V/I = 24/8 = 3Ω", "Simple division"),
             wrong("192Ω", "That's V×I. R = V/I = 24/8 = 3Ω.", "Multiplying instead of dividing"),
             wrong("0.33Ω", "That's I/V. R = V/I = 24/8 = 3Ω.", "Inverting the formula"),
             wrong("16Ω", "That's V-I. R = V/I = 24/8 = 3Ω.", "Subtracting instead of dividing")],
            ["1. Given: V=24V, I=8A", "2. R = V/I = 24/8 = 3Ω"], "level_2_ohms_law"),
    ])

    # 2.4 Unit conversions
    questions.extend([
        build_question(0, "Convert 2500 milliamps (mA) to amps (A).", "2.4", 2,
            [correct("2.5A", "2500mA ÷ 1000 = 2.5A", "milli = ÷1000"),
             wrong("0.0025A", "You divided by 1,000,000 instead of 1,000.", "Confusing milli with micro"),
             wrong("2,500,000A", "You multiplied instead of dividing.", "Multiplying instead of dividing"),
             wrong("25A", "You divided by 100 instead of 1000.", "Wrong power of 10")],
            ["1. milli (m) = ÷1000", "2. 2500mA ÷ 1000 = 2.5A"], "level_2_ohms_law"),

        build_question(0, "Convert 4.7kΩ to ohms.", "2.4", 1,
            [correct("4,700Ω", "4.7kΩ × 1000 = 4,700Ω", "kilo = ×1000"),
             wrong("0.0047Ω", "You divided instead of multiplying. kilo means ×1000.", "Dividing instead of multiplying"),
             wrong("47Ω", "You multiplied by 10 instead of 1000.", "Wrong multiplier"),
             wrong("470Ω", "You multiplied by 100 instead of 1000.", "Wrong power of 10")],
            ["1. kilo (k) = ×1000", "2. 4.7kΩ × 1000 = 4,700Ω"], "level_2_ohms_law"),

        build_question(0, "Convert 0.003A to milliamps.", "2.4", 2,
            [correct("3mA", "0.003A × 1000 = 3mA", "To convert A to mA, multiply by 1000"),
             wrong("0.000003mA", "You divided instead of multiplying.", "Dividing instead of multiplying"),
             wrong("30mA", "0.003 × 1000 = 3, not 30. Check decimal.", "Decimal place error"),
             wrong("300mA", "0.003 × 1000 = 3, not 300.", "Off by factor of 100")],
            ["1. To go from larger to smaller unit, multiply",
             "2. 0.003A × 1000 = 3mA"], "level_2_ohms_law"),

        build_question(0, "What is 2.2MΩ in ohms?", "2.4", 2,
            [correct("2,200,000Ω", "Mega (M) = ×1,000,000. 2.2 × 1,000,000 = 2,200,000Ω",
                     "M (mega) = 10⁶ = 1,000,000"),
             wrong("2,200Ω", "That would be 2.2kΩ. Mega is ×1,000,000, not ×1,000.", "Confusing mega with kilo"),
             wrong("22,000Ω", "That's 22kΩ. MΩ means ×1,000,000.", "Wrong multiplier"),
             wrong("220Ω", "Way too small. 2.2MΩ = 2,200,000Ω.", "Wrong conversion")],
            ["1. Mega (M) = ×1,000,000",
             "2. 2.2MΩ = 2.2 × 1,000,000 = 2,200,000Ω"], "level_2_ohms_law"),

        build_question(0, "Which is larger: 500mA or 0.6A?", "2.4", 2,
            [correct("0.6A is larger", "500mA = 0.5A. Since 0.6A > 0.5A, 0.6A is larger.",
                     "Convert to the same units before comparing"),
             wrong("500mA is larger", "500mA = 0.5A, which is less than 0.6A.", "Thinking bigger number = bigger value"),
             wrong("They are equal", "500mA = 0.5A, not 0.6A.", "Incorrect conversion"),
             wrong("Cannot compare different units", "You can always convert to compare. 500mA = 0.5A < 0.6A.", "Thinking different units can't be compared")],
            ["1. Convert to same units: 500mA = 0.5A",
             "2. Compare: 0.5A vs 0.6A",
             "3. 0.6A > 0.5A"], "level_2_ohms_law"),
    ])

    return questions


def topic_3_power():
    """Generate questions for Topic 3: Power Calculations."""
    questions = []

    # 3.1 P = V×I
    questions.extend([
        build_question(0, "A 12V battery delivers 2A to a circuit. What is the total power?", "3.1", 2,
            [correct("24W", "P = V×I = 12V × 2A = 24W", "P = V × I is the most basic power formula"),
             wrong("6V", "That's V/I. Use P = V×I = 12×2 = 24W.", "Dividing instead of multiplying"),
             wrong("14W", "That's V+I. Use P = V×I = 12×2 = 24W.", "Adding instead of multiplying"),
             wrong("144W", "That's V². P = V×I = 12×2 = 24W.", "Squaring voltage instead of multiplying by current")],
            ["1. Given: V=12V, I=2A", "2. P = V×I = 12×2 = 24W"], "level_3_power"),

        build_question(0, "An LED operates at 2V and 20mA. What power does it consume?", "3.1", 3,
            [correct("40mW", "Convert: 20mA = 0.02A. P = V×I = 2×0.02 = 0.04W = 40mW",
                     "LED power is typically in milliwatts"),
             wrong("40W", "Unit error! 20mA = 0.02A. P = 2×0.02 = 0.04W = 40mW.", "Forgetting mA to A conversion"),
             wrong("0.4W", "P = 2V × 0.02A = 0.04W = 40mW, not 0.4W.", "Decimal error"),
             wrong("10W", "That's V/I. P = V×I = 2×0.02 = 0.04W = 40mW.", "Wrong formula")],
            ["1. Convert: 20mA = 0.02A", "2. P = V×I = 2V × 0.02A = 0.04W = 40mW"], "level_3_power"),

        build_question(0, "A 120V outlet provides 10A to a heater. What is the power rating?", "3.1", 2,
            [correct("1200W (1.2kW)", "P = V×I = 120 × 10 = 1200W = 1.2kW",
                     "Household heaters typically use 1000-1500W"),
             wrong("12W", "That's V/I. P = V×I = 120×10 = 1200W.", "Dividing instead of multiplying"),
             wrong("130W", "That's V+I. P = V×I = 120×10 = 1200W.", "Adding instead of multiplying"),
             wrong("14400W", "That's V². P = V×I = 120×10 = 1200W.", "Squaring voltage")],
            ["1. P = V×I = 120V × 10A = 1200W", "2. Convert: 1200W = 1.2kW"], "level_3_power"),

        build_question(0, "A USB port supplies 5V at 500mA. What is the maximum power output?", "3.1", 2,
            [correct("2.5W", "500mA = 0.5A. P = V×I = 5 × 0.5 = 2.5W", "Standard USB 2.0 power"),
             wrong("2500W", "Convert mA to A first! 500mA = 0.5A. P = 5 × 0.5 = 2.5W.", "Not converting mA"),
             wrong("100W", "That's V/I with wrong units. P = 5 × 0.5 = 2.5W.", "Wrong calculation"),
             wrong("0.01W", "That's I/V. P = V×I = 5 × 0.5 = 2.5W.", "Wrong formula")],
            ["1. Convert: 500mA = 0.5A", "2. P = V×I = 5V × 0.5A = 2.5W"], "level_3_power"),
    ])

    # 3.2 P = I²R
    questions.extend([
        build_question(0, "What is the power dissipated by a 5Ω resistor carrying 2A?", "3.2", 3,
            [correct("20W", "P = I²R = (2)² × 5 = 4 × 5 = 20W", "Square the current, then multiply by R"),
             wrong("10W", "You forgot to square I. P = I²R = 2² × 5 = 4 × 5 = 20W.", "Forgetting to square current"),
             wrong("100W", "That's (IR)². P = I²R = 4 × 5 = 20W, not (2×5)² = 100.", "Squaring the entire product"),
             wrong("2.5W", "That's R/I². P = I²R = 2² × 5 = 20W.", "Inverting the formula")],
            ["1. Given: I=2A, R=5Ω", "2. P = I²R = 2² × 5 = 4 × 5 = 20W"], "level_3_power"),

        build_question(0, "A 100Ω resistor carries 50mA. What power does it dissipate?", "3.2", 3,
            [correct("0.25W (250mW)", "50mA = 0.05A. P = I²R = (0.05)² × 100 = 0.0025 × 100 = 0.25W",
                     "Always convert mA to A before squaring"),
             wrong("250W", "Convert mA first! 50mA = 0.05A. P = (0.05)² × 100 = 0.25W.", "Not converting mA"),
             wrong("5W", "P = (0.05)² × 100 = 0.0025 × 100 = 0.25W.", "Not squaring properly"),
             wrong("2.5W", "Off by 10×. P = 0.05² × 100 = 0.25W.", "Decimal error")],
            ["1. Convert: 50mA = 0.05A", "2. Square: (0.05)² = 0.0025",
             "3. P = 0.0025 × 100 = 0.25W = 250mW"], "level_3_power"),

        build_question(0, "3A flows through a 10Ω resistor. What is the power?", "3.2", 2,
            [correct("90W", "P = I²R = 3² × 10 = 9 × 10 = 90W", "Square first, then multiply"),
             wrong("30W", "Forgot to square I. P = I²R = 3² × 10 = 9 × 10 = 90W.", "Not squaring I"),
             wrong("900W", "That's (IR)² = (30)² = 900. P = I²R = 9 × 10 = 90W.", "Squaring the product"),
             wrong("60W", "Incorrect. P = 3² × 10 = 90W.", "Arithmetic error")],
            ["1. P = I²R = 3² × 10 = 9 × 10 = 90W"], "level_3_power"),
    ])

    # 3.3 P = V²/R
    questions.extend([
        build_question(0, "What power is dissipated by a 50Ω resistor with 10V across it?", "3.3", 3,
            [correct("2W", "P = V²/R = 10²/50 = 100/50 = 2W", "Square the voltage, then divide by R"),
             wrong("5W", "That's V/R squared wrong. P = V²/R = 100/50 = 2W.", "Not squaring V"),
             wrong("0.2W", "That's V/(R²). P = V²/R = 100/50 = 2W.", "Squaring R instead of V"),
             wrong("500W", "That's V²×R. P = V²/R = 100/50 = 2W.", "Multiplying instead of dividing")],
            ["1. P = V²/R = 10²/50 = 100/50 = 2W"], "level_3_power"),

        build_question(0, "A 240V appliance has 60Ω resistance. What is its power?", "3.3", 3,
            [correct("960W", "P = V²/R = 240²/60 = 57600/60 = 960W", "Square voltage first"),
             wrong("4W", "That's V/R, not V²/R. Square the voltage: 240² = 57600, then 57600/60 = 960W.", "Forgetting to square V"),
             wrong("14400W", "That's V² only. Don't forget to divide by R: 57600/60 = 960W.", "Forgetting to divide by R"),
             wrong("3456000W", "That's V²×R. Divide, don't multiply: 57600/60 = 960W.", "Multiplying instead of dividing")],
            ["1. V² = 240² = 57,600", "2. P = 57,600/60 = 960W"], "level_3_power"),

        build_question(0, "A 9V battery is connected to a 3Ω resistor. Find the power.", "3.3", 2,
            [correct("27W", "P = V²/R = 9²/3 = 81/3 = 27W", "Can also use P=VI or P=I²R"),
             wrong("3W", "That's V/R (which gives current). P = V²/R = 81/3 = 27W.", "Not squaring V"),
             wrong("81W", "That's V² without dividing by R. P = 81/3 = 27W.", "Forgot to divide"),
             wrong("243W", "That's V²×R. Divide! P = V²/R = 81/3 = 27W.", "Multiplying instead of dividing")],
            ["1. V² = 9² = 81", "2. P = 81/3 = 27W"], "level_3_power"),
    ])

    return questions


def topic_4_series():
    """Generate questions for Topic 4: Series Circuits."""
    questions = []

    # 4.1 Current in series
    questions.extend([
        build_question(0, "In a series circuit, if the current leaving the battery is 2A, what is the current through the third resistor?", "4.1", 1,
            [correct("2A", "In series, current is the same everywhere.", "Series = same current at every point"),
             wrong("0.67A", "You divided by 3. Current doesn't divide in series!", "Dividing current by number of resistors"),
             wrong("6A", "You multiplied by 3. Current stays the same in series.", "Multiplying current"),
             wrong("It depends on the resistance", "In series, current is identical everywhere regardless of resistance.", "Confusing series with parallel")],
            ["1. Series circuit = one path", "2. Same current everywhere",
             "3. I_battery = I_R1 = I_R2 = I_R3 = 2A"], "level_4_series_circuits"),

        build_question(0, "Three light bulbs are connected in series to a battery. If bulb 1 draws 0.5A, what do bulbs 2 and 3 draw?", "4.1", 1,
            [correct("0.5A each", "Series = same current through all components.", "All components share the same current path"),
             wrong("1.5A each", "Current doesn't increase. In series, all bulbs get the same 0.5A.", "Adding currents"),
             wrong("0.167A each", "Current doesn't split in series. Each gets 0.5A.", "Dividing among bulbs"),
             wrong("Different amounts depending on bulb resistance", "In series, current is the same regardless of resistance values.", "Confusing series with parallel behavior")],
            ["1. Series = one path for current",
             "2. Current is identical everywhere: 0.5A"], "level_4_series_circuits"),
    ])

    # 4.2 Voltage division
    questions.extend([
        build_question(0, "A 12V battery is connected to two series resistors: R1=3Ω and R2=6Ω. What is the voltage across R2?", "4.2", 3,
            [correct("8V", "Total R = 9Ω. I = 12/9 = 1.33A. V_R2 = I×R2 = 1.33×6 = 8V. Or: V_R2 = 12×(6/9) = 8V",
                     "Voltage divider: V_R2 = V_total × R2/(R1+R2)"),
             wrong("6V", "That's half of 12V, but voltages divide proportional to resistance, not equally.", "Assuming equal division"),
             wrong("4V", "That's the voltage across R1, not R2. V_R2 = 12×(6/9) = 8V.", "Calculating wrong resistor's voltage"),
             wrong("12V", "Total voltage is 12V, but it divides across the resistors. V_R2 = 8V.", "Not dividing voltage")],
            ["1. R_total = 3+6 = 9Ω", "2. V_R2 = V_total × R2/R_total",
             "3. V_R2 = 12 × 6/9 = 8V"], "level_4_series_circuits"),

        build_question(0, "In a voltage divider with R1=1kΩ and R2=2kΩ on a 9V supply, what is the output voltage across R2?", "4.2", 3,
            [correct("6V", "V_out = 9 × 2000/(1000+2000) = 9 × 2/3 = 6V",
                     "Voltage divider formula: V_out = V_in × R2/(R1+R2)"),
             wrong("3V", "That's V across R1. V_R2 = 9 × 2/(1+2) = 6V.", "Wrong resistor"),
             wrong("4.5V", "Not equal division. V_R2 = 9 × 2/3 = 6V.", "Assuming equal split"),
             wrong("18V", "Voltage divides, it doesn't increase. V_R2 = 6V.", "Multiplying instead")],
            ["1. V_out = V_in × R2/(R1+R2)",
             "2. V_out = 9 × 2000/3000 = 6V"], "level_4_series_circuits"),

        build_question(0, "A 24V source drives a series circuit with R1=4Ω, R2=8Ω, R3=12Ω. What is the voltage across R1?", "4.2", 3,
            [correct("4V", "R_total = 24Ω. V_R1 = 24 × 4/24 = 4V",
                     "Each resistor gets voltage proportional to its share of total R"),
             wrong("8V", "That's V_R2. V_R1 = 24 × 4/24 = 4V.", "Wrong resistor"),
             wrong("6V", "That's if you divided by 4. V_R1 = 24 × (4/24) = 4V.", "Arithmetic error"),
             wrong("24V", "That's total voltage. V_R1 = 24 × 4/24 = 4V.", "Not dividing voltage")],
            ["1. R_total = 4+8+12 = 24Ω",
             "2. V_R1 = 24V × (4/24) = 4V"], "level_4_series_circuits"),
    ])

    # 4.3 Total resistance (sum)
    questions.extend([
        build_question(0, "Three resistors (R1=2Ω, R2=3Ω, R3=5Ω) are in series. What is the total resistance?", "4.3", 2,
            [correct("10Ω", "R_total = R1+R2+R3 = 2+3+5 = 10Ω", "Series resistances simply add"),
             wrong("0.97Ω", "That's the parallel formula! For series, just add: 2+3+5 = 10Ω.", "Using parallel formula"),
             wrong("30Ω", "That's R1×R2×R3. Just add: 2+3+5 = 10Ω.", "Multiplying instead of adding"),
             wrong("3.33Ω", "That's the average. Add them: 2+3+5 = 10Ω.", "Averaging instead of summing")],
            ["1. Series: R_total = R1+R2+R3", "2. R_total = 2+3+5 = 10Ω"], "level_4_series_circuits"),

        build_question(0, "What is the total resistance of 4.7kΩ and 10kΩ in series?", "4.3", 2,
            [correct("14.7kΩ", "R_total = 4.7kΩ + 10kΩ = 14.7kΩ", "Just add them (keep units same)"),
             wrong("3.19kΩ", "That's the parallel formula. For series: 4.7+10 = 14.7kΩ.", "Using parallel formula"),
             wrong("47kΩ", "That's a product. Simply add: 4.7+10 = 14.7kΩ.", "Multiplying"),
             wrong("7.35kΩ", "That's the average. Just add: 4.7+10 = 14.7kΩ.", "Averaging")],
            ["1. Series: just add", "2. R_total = 4.7 + 10 = 14.7kΩ"], "level_4_series_circuits"),

        build_question(0, "Five 100Ω resistors are in series. What is the total resistance?", "4.3", 1,
            [correct("500Ω", "R_total = 5 × 100Ω = 500Ω", "Equal resistors in series: R_total = n × R"),
             wrong("20Ω", "That's 100/5 (parallel formula). Series: 5 × 100 = 500Ω.", "Using parallel formula"),
             wrong("100Ω", "That would be true if only one resistor. 5 in series: 5 × 100 = 500Ω.", "Not adding them up"),
             wrong("10,000,000,000Ω", "Don't raise to a power! Just multiply: 5 × 100 = 500Ω.", "Exponential instead of multiplication")],
            ["1. Five identical 100Ω in series",
             "2. R_total = 100+100+100+100+100 = 500Ω"], "level_4_series_circuits"),
    ])

    # 4.4 Power in series
    questions.extend([
        build_question(0, "In a series circuit with a 12V battery and total resistance of 6Ω, what is the total power?", "4.4", 3,
            [correct("24W", "I = V/R = 12/6 = 2A. P = V×I = 12×2 = 24W. Or P = V²/R = 144/6 = 24W.",
                     "Multiple power formulas give the same answer"),
             wrong("2W", "That's just I. P = V×I = 12×2 = 24W.", "Confusing current with power"),
             wrong("72W", "That's V×R. P = V²/R = 144/6 = 24W.", "Using V×R instead of V²/R"),
             wrong("8W", "Incorrect. P = V²/R = 144/6 = 24W.", "Arithmetic error")],
            ["1. I = V/R = 12/6 = 2A",
             "2. P = V×I = 12×2 = 24W"], "level_4_series_circuits"),

        build_question(0, "R1=4Ω and R2=8Ω in series with a 6V battery. What power does R2 dissipate?", "4.4", 4,
            [correct("2W", "R_total=12Ω. I=6/12=0.5A. P_R2=I²R2=(0.5)²×8=0.25×8=2W.",
                     "Find total I first, then use P=I²R for individual resistor"),
             wrong("4.5W", "That's V²/R2 using total voltage. Must find actual V across R2 first.", "Using total V across one resistor"),
             wrong("0.5W", "That's the current, not power. P = I²R = 0.25×8 = 2W.", "Confusing I with P"),
             wrong("3W", "Check math. I=0.5A, P=0.5²×8=0.25×8=2W.", "Arithmetic error")],
            ["1. R_total = 4+8 = 12Ω", "2. I = 6/12 = 0.5A",
             "3. P_R2 = I²R2 = 0.25×8 = 2W"], "level_4_series_circuits"),
    ])

    return questions


def topic_5_parallel():
    """Generate questions for Topic 5: Parallel Circuits."""
    questions = []

    # 5.1 Voltage in parallel
    questions.extend([
        build_question(0, "In a parallel circuit with a 12V battery, what is the voltage across each branch?", "5.1", 1,
            [correct("12V", "In parallel, voltage is the same across all branches.", "Parallel = same voltage"),
             wrong("It depends on branch resistance", "Voltage is the same regardless of resistance in parallel. Current varies.", "Confusing with current"),
             wrong("6V", "Voltage doesn't split in parallel! Each branch gets the full 12V.", "Dividing voltage by branches"),
             wrong("4V", "That's 12V/3 branches. Voltage doesn't divide in parallel.", "Dividing by number of branches")],
            ["1. Parallel = same voltage across all branches",
             "2. V_branch1 = V_branch2 = V_battery = 12V"], "level_5_parallel_circuits"),

        build_question(0, "A 9V battery powers three parallel resistors. The voltage across R1 is measured as 9V. What is the voltage across R3?", "5.1", 1,
            [correct("9V", "In parallel, all branches have the same voltage: 9V.", "All branches see the full source voltage"),
             wrong("3V", "Voltage doesn't divide in parallel. All branches get 9V.", "Dividing by 3"),
             wrong("27V", "Voltage doesn't add in parallel. Each branch is 9V.", "Multiplying by 3"),
             wrong("Cannot determine without R3 value", "In parallel, voltage is always the same across all branches regardless of resistance.", "Overthinking the problem")],
            ["1. Parallel circuit rule: V is the same across all branches",
             "2. V_R3 = V_R1 = V_battery = 9V"], "level_5_parallel_circuits"),
    ])

    # 5.2 Current division
    questions.extend([
        build_question(0, "A 12V battery powers two parallel resistors: R1=4Ω and R2=12Ω. What is the current through R1?", "5.2", 3,
            [correct("3A", "I_R1 = V/R1 = 12/4 = 3A", "In parallel, use V/R for each branch"),
             wrong("1A", "That's the current through R2 (12/12). I_R1 = 12/4 = 3A.", "Wrong resistor"),
             wrong("4A", "Total I = 3+1 = 4A. But I_R1 = 12/4 = 3A.", "Using total current"),
             wrong("0.75A", "That would need R=16Ω. I_R1 = V/R1 = 12/4 = 3A.", "Arithmetic error")],
            ["1. In parallel, V is the same across all branches: 12V",
             "2. I_R1 = V/R1 = 12/4 = 3A",
             "3. I_R2 = V/R2 = 12/12 = 1A",
             "4. Total I = 3+1 = 4A"], "level_5_parallel_circuits"),

        build_question(0, "The total current entering a parallel circuit is 5A. Branch 1 carries 2A. What does branch 2 carry?", "5.2", 2,
            [correct("3A", "By KCL, currents must add up: I_total = I_1 + I_2, so I_2 = 5-2 = 3A.",
                     "Total current entering = sum of branch currents"),
             wrong("5A", "Each branch doesn't carry the total. I_2 = 5-2 = 3A.", "Thinking each branch carries total"),
             wrong("2.5A", "Current doesn't split equally (unless R values are equal). I_2 = 5-2 = 3A.", "Assuming equal split"),
             wrong("10A", "Current doesn't increase. I_2 = 5-2 = 3A.", "Adding instead of subtracting")],
            ["1. KCL: total current in = sum of branch currents",
             "2. I_2 = I_total - I_1 = 5-2 = 3A"], "level_5_parallel_circuits"),

        build_question(0, "Two equal 10Ω resistors are in parallel with a 20V source. What is the current through each?", "5.2", 2,
            [correct("2A each", "I = V/R = 20/10 = 2A for each resistor.", "Equal resistors split current equally"),
             wrong("1A each", "That would be if R=20Ω. I = 20/10 = 2A each.", "Using total R"),
             wrong("4A each", "4A is the total current. Each branch carries 20/10 = 2A.", "Using parallel R"),
             wrong("10A each", "I = V/R = 20/10 = 2A, not 10A.", "Arithmetic error")],
            ["1. V across each = 20V (parallel)",
             "2. I each = V/R = 20/10 = 2A",
             "3. I_total = 2+2 = 4A"], "level_5_parallel_circuits"),
    ])

    # 5.3 Total resistance (reciprocal)
    questions.extend([
        build_question(0, "Two resistors (6Ω and 3Ω) are in parallel. What is the total resistance?", "5.3", 3,
            [correct("2Ω", "1/R = 1/6 + 1/3 = 1/6 + 2/6 = 3/6. R = 2Ω. Or: (6×3)/(6+3) = 18/9 = 2Ω",
                     "Parallel R is always less than the smallest individual R"),
             wrong("9Ω", "That's R1+R2 (series formula). Use 1/R = 1/R1 + 1/R2.", "Using series formula"),
             wrong("4.5Ω", "That's the average. Use reciprocal: (6×3)/(6+3) = 2Ω.", "Averaging"),
             wrong("18Ω", "That's R1×R2. Must divide by sum: 18/(6+3) = 2Ω.", "Only multiplying, not dividing")],
            ["1. 1/R_total = 1/6 + 1/3 = 3/6 = 1/2",
             "2. R_total = 2Ω",
             "3. Check: 2Ω < 3Ω (smallest resistor) ✓"], "level_5_parallel_circuits"),

        build_question(0, "Three 30Ω resistors are in parallel. What is the total resistance?", "5.3", 3,
            [correct("10Ω", "For n equal resistors: R_total = R/n = 30/3 = 10Ω",
                     "Equal resistors in parallel: total = R/n"),
             wrong("90Ω", "That's series (30+30+30). Parallel: 30/3 = 10Ω.", "Using series formula"),
             wrong("30Ω", "Total parallel R is less than any single R. R_total = 30/3 = 10Ω.", "Not calculating"),
             wrong("0.1Ω", "That's 1/R. The total = 30/3 = 10Ω.", "Forgetting to invert")],
            ["1. For n identical resistors in parallel: R_total = R/n",
             "2. R_total = 30/3 = 10Ω"], "level_5_parallel_circuits"),

        build_question(0, "Calculate the total resistance: 10Ω in parallel with 15Ω.", "5.3", 3,
            [correct("6Ω", "R = (10×15)/(10+15) = 150/25 = 6Ω", "Product over sum for two resistors"),
             wrong("25Ω", "That's series (10+15). Parallel: (10×15)/(10+15) = 6Ω.", "Series formula"),
             wrong("12.5Ω", "That's the average. Use (10×15)/(10+15) = 6Ω.", "Averaging"),
             wrong("150Ω", "That's R1×R2. Must also divide: 150/25 = 6Ω.", "Forgot to divide by sum")],
            ["1. Two-resistor shortcut: R = (R1×R2)/(R1+R2)",
             "2. R = (10×15)/(10+15) = 150/25 = 6Ω",
             "3. Check: 6Ω < 10Ω ✓"], "level_5_parallel_circuits"),
    ])

    # 5.4 Power in parallel
    questions.extend([
        build_question(0, "A 12V battery powers R1=6Ω and R2=4Ω in parallel. What is the total power?", "5.4", 4,
            [correct("60W", "P_R1 = V²/R1 = 144/6 = 24W. P_R2 = 144/4 = 36W. Total = 60W.",
                     "In parallel, calculate power for each branch and add"),
             wrong("24W", "That's only P_R1. Include R2: P_total = 24+36 = 60W.", "Only one branch"),
             wrong("36W", "That's only P_R2. Include R1: P_total = 24+36 = 60W.", "Only one branch"),
             wrong("14.4W", "Incorrect. P_total = V²/R1 + V²/R2 = 24+36 = 60W.", "Using wrong R")],
            ["1. P_R1 = V²/R1 = 144/6 = 24W",
             "2. P_R2 = V²/R2 = 144/4 = 36W",
             "3. P_total = 24+36 = 60W"], "level_5_parallel_circuits"),

        build_question(0, "Which resistor dissipates more power in a parallel circuit: a larger or smaller resistance?", "5.4", 2,
            [correct("The smaller resistance", "P = V²/R. With same V, smaller R means larger P.",
                     "In parallel (same V): smaller R = more power = more current"),
             wrong("The larger resistance", "In parallel, P = V²/R. Larger R gives LESS power.", "Confusing with series"),
             wrong("They dissipate equal power", "Only if R values are equal. Otherwise smaller R dissipates more.", "Incorrect assumption"),
             wrong("Cannot determine without more info", "With same voltage (parallel), P = V²/R tells us smaller R = more P.", "Overthinking")],
            ["1. In parallel, V is the same for all branches",
             "2. P = V²/R (V is constant)",
             "3. Smaller R → larger P"], "level_5_parallel_circuits"),
    ])

    return questions


def topic_6_components():
    """Generate questions for Topic 6: Components."""
    questions = []

    # 6.1 Resistor color codes
    questions.extend([
        build_question(0, "What does the resistor color code Orange-Orange-Brown represent?", "6.1", 2,
            [correct("330Ω", "Orange=3, Orange=3, Brown=×10. So 33×10 = 330Ω.", "First two bands = digits, third = multiplier"),
             wrong("33Ω", "Forgot multiplier! Brown = ×10. 33×10 = 330Ω.", "Forgetting multiplier"),
             wrong("3,300Ω", "Brown = ×10, not ×100. 33×10 = 330Ω.", "Wrong multiplier"),
             wrong("331Ω", "Don't add bands. It's (3)(3)×10 = 330Ω.", "Adding instead of place value")],
            ["1. Orange=3, Orange=3 → 33",
             "2. Brown = ×10¹ = ×10",
             "3. 33 × 10 = 330Ω"], "level_6_components"),

        build_question(0, "What is the value of a resistor with Brown-Black-Red bands?", "6.1", 2,
            [correct("1,000Ω (1kΩ)", "Brown=1, Black=0, Red=×100. So 10×100 = 1,000Ω = 1kΩ.", "Red multiplier = ×100"),
             wrong("100Ω", "Red = ×100, not ×10. 10×100 = 1,000Ω.", "Wrong multiplier for red"),
             wrong("102Ω", "Don't just concatenate! 10 × 100 = 1,000Ω.", "Treating red as digit"),
             wrong("10,000Ω", "Red = ×100, not ×1000. 10×100 = 1,000Ω.", "Confusing red with orange")],
            ["1. Brown=1, Black=0 → 10",
             "2. Red = ×10² = ×100",
             "3. 10 × 100 = 1,000Ω = 1kΩ"], "level_6_components"),

        build_question(0, "A resistor has Yellow-Violet-Orange bands. What is its value?", "6.1", 3,
            [correct("47,000Ω (47kΩ)", "Yellow=4, Violet=7, Orange=×1000. So 47×1000 = 47kΩ.", "Orange = ×1000"),
             wrong("470Ω", "Orange = ×1000, not ×10. 47×1000 = 47kΩ.", "Wrong multiplier"),
             wrong("4,700Ω", "Orange = ×1000, not ×100. 47×1000 = 47kΩ.", "Off by one power"),
             wrong("47Ω", "Forgot multiplier entirely. 47 × 1000 = 47kΩ.", "No multiplier")],
            ["1. Yellow=4, Violet=7 → 47",
             "2. Orange = ×10³ = ×1000",
             "3. 47 × 1000 = 47,000Ω = 47kΩ"], "level_6_components"),

        build_question(0, "What color code represents a 2.2kΩ resistor?", "6.1", 3,
            [correct("Red-Red-Red", "2.2kΩ = 2200Ω = 22 × 100. Red=2, Red=2, Red=×100.",
                     "All three bands are red!"),
             wrong("Red-Red-Orange", "That would be 22×1000 = 22kΩ, not 2.2kΩ.", "Wrong multiplier"),
             wrong("Red-Red-Brown", "That would be 22×10 = 220Ω, not 2.2kΩ.", "Wrong multiplier"),
             wrong("Red-Black-Red", "That would be 20×100 = 2000Ω = 2kΩ, not 2.2kΩ.", "Wrong second digit")],
            ["1. 2.2kΩ = 2,200Ω = 22 × 100",
             "2. First digit: 2 = Red",
             "3. Second digit: 2 = Red",
             "4. Multiplier: ×100 = Red"], "level_6_components"),

        build_question(0, "What does a gold tolerance band mean on a resistor?", "6.1", 2,
            [correct("±5% tolerance", "Gold = 5% tolerance. The actual value is within 5% of the stated value.",
                     "Gold = 5%, Silver = 10%, No band = 20%"),
             wrong("±1% tolerance", "1% tolerance uses a brown band. Gold is 5%.", "Confusing with brown"),
             wrong("±10% tolerance", "10% is silver. Gold is 5%.", "Confusing gold with silver"),
             wrong("±20% tolerance", "20% means no tolerance band. Gold = 5%.", "Confusing with no band")],
            ["1. Gold tolerance = ±5%",
             "2. Silver tolerance = ±10%",
             "3. No band = ±20%",
             "4. Brown = ±1%"], "level_6_components"),
    ])

    # 6.2 Capacitors
    questions.extend([
        build_question(0, "What does a capacitor store?", "6.2", 1,
            [correct("Electrical energy in an electric field", "Capacitors store energy by accumulating charge on two plates separated by a dielectric.",
                     "C = Q/V (capacitance = charge/voltage)"),
             wrong("Electrical energy in a magnetic field", "That's an inductor. Capacitors use electric fields.", "Confusing with inductors"),
             wrong("Current", "Current flows through a capacitor during charging, but it stores charge/energy.", "Confusing current with stored energy"),
             wrong("Resistance", "Capacitors don't store resistance. They store energy via charge separation.", "Incorrect concept")],
            ["1. Capacitors store energy in an electric field",
             "2. They accumulate charge on parallel plates",
             "3. Unit: Farads (F)"], "level_6_components"),

        build_question(0, "What happens to total capacitance when capacitors are connected in parallel?", "6.2", 3,
            [correct("Capacitances add: C_total = C1 + C2 + ...", "Parallel capacitors add directly, similar to series resistors.",
                     "Capacitors in parallel ADD (opposite of resistors!)"),
             wrong("Reciprocals add: 1/C = 1/C1 + 1/C2", "That's for series capacitors, not parallel.", "Confusing series and parallel"),
             wrong("Capacitance stays the same", "Adding more capacitors in parallel increases total capacitance.", "Incorrect"),
             wrong("Capacitance decreases", "Parallel capacitors increase total capacitance, they don't decrease it.", "Opposite of correct")],
            ["1. Parallel capacitors: C_total = C1 + C2 + ...",
             "2. Series capacitors: 1/C_total = 1/C1 + 1/C2 + ...",
             "3. Note: OPPOSITE of resistor rules!"], "level_6_components"),

        build_question(0, "What is the time constant (τ) of an RC circuit with R=1kΩ and C=100μF?", "6.2", 4,
            [correct("0.1 seconds", "τ = RC = 1000Ω × 0.0001F = 0.1s",
                     "τ = RC; capacitor reaches 63.2% charge in one time constant"),
             wrong("100 seconds", "Convert units! 100μF = 0.0001F. τ = 1000 × 0.0001 = 0.1s.", "Not converting μF"),
             wrong("10 seconds", "τ = 1000 × 0.0001 = 0.1s, not 10s.", "Decimal error"),
             wrong("0.001 seconds", "Check math: τ = 1000 × 0.0001 = 0.1s.", "Conversion error")],
            ["1. Convert: 1kΩ=1000Ω, 100μF=0.0001F",
             "2. τ = RC = 1000 × 0.0001 = 0.1s"], "level_6_components"),
    ])

    # 6.3 Diodes
    questions.extend([
        build_question(0, "What is the main property of a diode?", "6.3", 2,
            [correct("It allows current to flow in only one direction", "Diodes conduct from anode (+) to cathode (-) and block reverse current.",
                     "Think of a diode as a one-way valve for current"),
             wrong("It stores energy", "That's a capacitor or inductor, not a diode.", "Confusing with capacitor"),
             wrong("It amplifies signals", "That's a transistor. Diodes only allow/block current flow.", "Confusing with transistor"),
             wrong("It limits voltage to a fixed value", "That's specifically a Zener diode, not all diodes.", "Only true for Zener diodes")],
            ["1. Diode = one-way valve for current",
             "2. Anode (+) → Cathode (-): current flows",
             "3. Reverse: current blocked"], "level_6_components"),

        build_question(0, "What is the typical forward voltage drop of a silicon diode?", "6.3", 2,
            [correct("~0.7V", "Silicon diodes have approximately 0.6-0.7V forward voltage drop.",
                     "Silicon ≈ 0.7V, Germanium ≈ 0.3V, LED ≈ 1.8-3.3V"),
             wrong("~0.3V", "That's a germanium diode. Silicon is approximately 0.7V.", "Confusing with germanium"),
             wrong("~1.5V", "That's close to an LED. A regular silicon diode drops about 0.7V.", "Confusing with LED"),
             wrong("~5V", "Way too high. Silicon diodes drop approximately 0.7V.", "Incorrect value")],
            ["1. Silicon diode: ~0.7V forward drop",
             "2. Germanium diode: ~0.3V",
             "3. LED: 1.8-3.3V depending on color"], "level_6_components"),

        build_question(0, "An LED has a forward voltage of 2V and needs 20mA. With a 5V supply, what series resistor is needed?", "6.3", 4,
            [correct("150Ω", "V_resistor = 5V - 2V = 3V. R = V/I = 3V/0.02A = 150Ω.",
                     "Subtract LED voltage from supply, then use Ohm's law"),
             wrong("250Ω", "Don't use the full 5V. Subtract LED drop: R = (5-2)/0.02 = 150Ω.", "Using full supply voltage"),
             wrong("100Ω", "V_resistor = 5-2 = 3V, R = 3/0.02 = 150Ω, not 100Ω.", "Arithmetic error"),
             wrong("10Ω", "V_resistor = 3V. R = 3V/0.02A = 150Ω.", "Wrong calculation")],
            ["1. V across resistor = 5V - 2V = 3V",
             "2. Convert: 20mA = 0.02A",
             "3. R = V/I = 3/0.02 = 150Ω"], "level_6_components"),
    ])

    # 6.4 Inductors
    questions.extend([
        build_question(0, "What does an inductor store energy in?", "6.4", 2,
            [correct("A magnetic field", "Inductors store energy in the magnetic field created by current flow through a coil.",
                     "Inductor = magnetic field, Capacitor = electric field"),
             wrong("An electric field", "That's a capacitor. Inductors use magnetic fields.", "Confusing with capacitor"),
             wrong("Chemical energy", "That's a battery. Inductors store energy magnetically.", "Confusing with battery"),
             wrong("Heat", "Ideal inductors store energy, they don't dissipate it as heat.", "Confusing storage with dissipation")],
            ["1. Inductors store energy in a magnetic field",
             "2. Energy stored: E = ½LI²",
             "3. Unit: Henrys (H)"], "level_6_components"),

        build_question(0, "What is the unit of inductance?", "6.4", 1,
            [correct("Henry (H)", "Inductance is measured in Henrys, named after Joseph Henry.",
                     "Common values: μH (microhenrys), mH (millihenrys)"),
             wrong("Farad (F)", "Farads measure capacitance, not inductance.", "Confusing with capacitance"),
             wrong("Ohm (Ω)", "Ohms measure resistance. Inductance is in Henrys.", "Confusing with resistance"),
             wrong("Tesla (T)", "Teslas measure magnetic flux density, not inductance.", "Confusing with magnetic field units")],
            ["1. Inductance unit: Henry (H)",
             "2. Named after Joseph Henry",
             "3. L is the symbol for inductance"], "level_6_components"),
    ])

    return questions


def topic_7_kirchhoff():
    """Generate questions for Topic 7: Kirchhoff's Laws."""
    questions = []

    # 7.1 KCL
    questions.extend([
        build_question(0, "At a junction in a circuit, 5A enters from wire A and 3A enters from wire B. What current leaves through wire C?", "7.1", 2,
            [correct("8A", "By KCL: current in = current out. 5A + 3A = 8A must leave through C.",
                     "KCL: sum of currents entering = sum of currents leaving"),
             wrong("2A", "That's 5-3. Both enter, so add: 5+3 = 8A leaves.", "Subtracting instead of adding"),
             wrong("15A", "That's 5×3. Just add the currents: 5+3 = 8A.", "Multiplying instead of adding"),
             wrong("5A", "Both currents enter. Total leaving = 5+3 = 8A.", "Ignoring one current")],
            ["1. KCL: current entering a node = current leaving",
             "2. Entering: 5A + 3A = 8A",
             "3. Leaving: 8A through wire C"], "level_7_kirchhoff"),

        build_question(0, "Three wires meet at a node. Wire 1 brings 4A in, wire 2 takes 1A out. What does wire 3 do?", "7.1", 2,
            [correct("3A flows out through wire 3", "KCL: 4A in = 1A out + I₃ out. I₃ = 4-1 = 3A out.",
                     "Current is conserved at every node"),
             wrong("5A flows out", "4A in - 1A out = 3A, not 5A.", "Adding instead of subtracting"),
             wrong("4A flows out", "1A already leaves through wire 2. So wire 3 = 4-1 = 3A.", "Ignoring wire 2"),
             wrong("3A flows in", "If 3A also flowed in, we'd have 7A entering with only 1A leaving. Wire 3 must carry 3A OUT.", "Wrong direction")],
            ["1. KCL at the node: Σ I_in = Σ I_out",
             "2. 4A = 1A + I₃",
             "3. I₃ = 3A (out)"], "level_7_kirchhoff"),

        build_question(0, "What does Kirchhoff's Current Law (KCL) state?", "7.1", 1,
            [correct("The sum of currents entering a node equals the sum leaving", "KCL is based on conservation of charge - no charge accumulates at a node.",
                     "Also stated as: the algebraic sum of currents at a node = 0"),
             wrong("The sum of voltages around a loop equals zero", "That's Kirchhoff's Voltage Law (KVL), not KCL.", "Confusing KCL with KVL"),
             wrong("Current is always constant in a circuit", "That's only true for series circuits, not a general law.", "Too narrow"),
             wrong("Current flows from high to low potential", "That's true but it's not what KCL states.", "Different concept")],
            ["1. KCL: Σ I_in = Σ I_out at any node",
             "2. Based on conservation of charge",
             "3. Applies to every junction/node in a circuit"], "level_7_kirchhoff"),
    ])

    # 7.2 KVL
    questions.extend([
        build_question(0, "A loop has a 12V battery, and voltage drops of 4V and 5V across two resistors. What is the voltage across the third resistor?", "7.2", 2,
            [correct("3V", "KVL: 12V = 4V + 5V + V₃. V₃ = 12-4-5 = 3V.",
                     "KVL: voltage rises = voltage drops around any loop"),
             wrong("21V", "That adds everything. V₃ = 12 - 4 - 5 = 3V.", "Adding all values"),
             wrong("9V", "V₃ = 12 - 4 - 5 = 3V, not 12-4=8 or similar.", "Only subtracting one drop"),
             wrong("1V", "Check arithmetic: 12-4-5 = 3V, not 1V.", "Arithmetic error")],
            ["1. KVL: sum of voltages around a loop = 0",
             "2. 12V = V_R1 + V_R2 + V_R3",
             "3. V_R3 = 12 - 4 - 5 = 3V"], "level_7_kirchhoff"),

        build_question(0, "What does Kirchhoff's Voltage Law (KVL) state?", "7.2", 1,
            [correct("The sum of all voltages around any closed loop is zero", "KVL is based on conservation of energy.",
                     "Voltage rises (sources) = voltage drops (loads)"),
             wrong("The sum of currents at a node is zero", "That's Kirchhoff's Current Law (KCL).", "Confusing KVL with KCL"),
             wrong("Voltage is constant in parallel circuits", "While true, that's a property of parallel circuits, not KVL.", "Different concept"),
             wrong("Voltage always equals IR", "That's Ohm's Law, not Kirchhoff's Voltage Law.", "Confusing with Ohm's Law")],
            ["1. KVL: Σ V around any closed loop = 0",
             "2. Based on conservation of energy",
             "3. Source voltages = total voltage drops"], "level_7_kirchhoff"),

        build_question(0, "In a loop with a 9V battery, R1 drops 3V, R2 drops 2V, R3 drops ?V. Find V_R3.", "7.2", 2,
            [correct("4V", "KVL: 9 = 3 + 2 + V₃. V₃ = 9-3-2 = 4V.", "All voltage must be accounted for"),
             wrong("14V", "Sum must equal source (9V). V₃ = 9-3-2 = 4V.", "Adding all values"),
             wrong("6V", "V₃ = 9-3-2 = 4V, not 9-3 = 6V.", "Forgot one drop"),
             wrong("2V", "Check: V₃ = 9-3-2 = 4V.", "Arithmetic error")],
            ["1. KVL: V_source = V_R1 + V_R2 + V_R3",
             "2. 9 = 3 + 2 + V_R3",
             "3. V_R3 = 4V"], "level_7_kirchhoff"),
    ])

    return questions


def topic_8_advanced():
    """Generate questions for Topic 8: Advanced Topics."""
    questions = []

    # 8.1 Thevenin/Norton
    questions.extend([
        build_question(0, "What does a Thevenin equivalent circuit consist of?", "8.1", 3,
            [correct("A voltage source in series with a resistance", "Thevenin: V_th (open-circuit voltage) in series with R_th (equivalent resistance).",
                     "Any linear circuit can be reduced to V_th + R_th in series"),
             wrong("A current source in parallel with a resistance", "That's a Norton equivalent, not Thevenin.", "Confusing Thevenin with Norton"),
             wrong("Just a voltage source", "Thevenin also includes a series resistance (R_th).", "Missing the resistance"),
             wrong("Two resistors in series", "Thevenin includes a voltage source, not just resistors.", "Missing the source")],
            ["1. Thevenin: V_th + R_th in series",
             "2. V_th = open-circuit voltage",
             "3. R_th = resistance seen from terminals (sources off)"], "level_8_advanced"),

        build_question(0, "To find R_th (Thevenin resistance), what do you do with voltage sources?", "8.1", 4,
            [correct("Replace them with short circuits (wires)", "Ideal voltage sources have zero internal resistance, so they become short circuits.",
                     "V sources → short. I sources → open."),
             wrong("Replace them with open circuits", "That's for current sources. Voltage sources become short circuits.", "Confusing V and I source treatment"),
             wrong("Leave them as they are", "Sources must be deactivated to find R_th.", "Not deactivating sources"),
             wrong("Remove them entirely", "Don't remove - replace V sources with shorts (wires) to maintain the circuit topology.", "Removing instead of replacing")],
            ["1. To find R_th, deactivate all independent sources",
             "2. Voltage sources → short circuits (wires)",
             "3. Current sources → open circuits (breaks)",
             "4. Then calculate resistance from the terminals"], "level_8_advanced"),

        build_question(0, "What is the Norton equivalent of a circuit with V_th=12V and R_th=4Ω?", "8.1", 4,
            [correct("3A current source in parallel with 4Ω", "I_N = V_th/R_th = 12/4 = 3A. R_N = R_th = 4Ω in parallel.",
                     "Norton and Thevenin share the same R value"),
             wrong("3A current source in series with 4Ω", "Norton has the source in PARALLEL with R, not series.", "Wrong topology"),
             wrong("48A current source in parallel with 4Ω", "I_N = V_th/R_th = 12/4 = 3A, not 12×4.", "Multiplying instead of dividing"),
             wrong("0.33A current source in parallel with 4Ω", "I_N = V_th/R_th = 12/4 = 3A, not 4/12.", "Inverting division")],
            ["1. I_N = V_th/R_th = 12/4 = 3A",
             "2. R_N = R_th = 4Ω",
             "3. Norton: 3A source in parallel with 4Ω"], "level_8_advanced"),
    ])

    # 8.2 Wheatstone Bridge
    questions.extend([
        build_question(0, "When is a Wheatstone bridge balanced?", "8.2", 3,
            [correct("When R1/R2 = R3/R4 (opposite ratios are equal)", "A balanced bridge has zero current through the galvanometer.",
                     "At balance: R1×R4 = R2×R3"),
             wrong("When all four resistors are equal", "Equal resistors is one case, but balance only requires R1/R2 = R3/R4.", "Too restrictive"),
             wrong("When current flows through the galvanometer", "Balance means NO current through the galvanometer.", "Opposite of balance"),
             wrong("When total resistance is zero", "That would be a short circuit, not a balanced bridge.", "Wrong concept")],
            ["1. Balanced when: R1/R2 = R3/R4",
             "2. Or equivalently: R1×R4 = R2×R3",
             "3. At balance: no current through galvanometer/detector"], "level_8_advanced"),

        build_question(0, "In a balanced Wheatstone bridge, R1=100Ω, R2=200Ω, R3=150Ω. Find R4.", "8.2", 4,
            [correct("300Ω", "At balance: R1/R2 = R3/R4 → R4 = R2×R3/R1 = 200×150/100 = 300Ω.",
                     "Cross-multiply to solve: R1×R4 = R2×R3"),
             wrong("250Ω", "R4 = R2×R3/R1 = 200×150/100 = 300Ω, not 250.", "Arithmetic error"),
             wrong("75Ω", "R4 = R2×R3/R1 = 30000/100 = 300Ω.", "Dividing wrong pair"),
             wrong("133Ω", "R4 = R2×R3/R1 = 30000/100 = 300Ω.", "Wrong formula")],
            ["1. Balance: R1×R4 = R2×R3",
             "2. R4 = R2×R3/R1 = (200×150)/100 = 300Ω"], "level_8_advanced"),
    ])

    # 8.3 RC time constants
    questions.extend([
        build_question(0, "What percentage of full charge does a capacitor reach after one time constant (1τ)?", "8.3", 3,
            [correct("63.2%", "After 1τ, the capacitor charges to 1 - e⁻¹ ≈ 63.2% of full voltage.",
                     "After 5τ, the capacitor is considered fully charged (99.3%)"),
             wrong("50%", "50% would require τ×ln(2) ≈ 0.693τ. At 1τ it's 63.2%.", "Assuming half"),
             wrong("100%", "Full charge takes approximately 5τ. At 1τ it's only 63.2%.", "Assuming instant full charge"),
             wrong("37%", "37% is the REMAINING charge during discharging. Charging reaches 63.2% at 1τ.", "Confusing charge with discharge")],
            ["1. Charging: V(t) = V_max × (1 - e^(-t/τ))",
             "2. At t = τ: V = V_max × (1 - e⁻¹) = 0.632 × V_max",
             "3. 5τ ≈ 99.3% (considered fully charged)"], "level_8_advanced"),

        build_question(0, "What is the time constant of a circuit with R=10kΩ and C=47μF?", "8.3", 3,
            [correct("0.47 seconds", "τ = RC = 10,000Ω × 0.000047F = 0.47s",
                     "τ = R × C (ohms × farads = seconds)"),
             wrong("470 seconds", "Convert μF! 47μF = 0.000047F. τ = 10000 × 0.000047 = 0.47s.", "Not converting μF"),
             wrong("4.7 seconds", "τ = 10,000 × 0.000047 = 0.47s, not 4.7s.", "Decimal error"),
             wrong("0.0047 seconds", "τ = 10,000 × 0.000047 = 0.47s.", "Conversion error")],
            ["1. Convert: 10kΩ=10,000Ω, 47μF=0.000047F",
             "2. τ = RC = 10,000 × 0.000047 = 0.47s"], "level_8_advanced"),

        build_question(0, "How many time constants does it take for a capacitor to be considered fully charged?", "8.3", 2,
            [correct("5τ (about 99.3% charged)", "After 5 time constants, the capacitor reaches 99.3% of full charge.",
                     "Rule of thumb: 5τ = fully charged"),
             wrong("1τ (100% charged)", "At 1τ, only 63.2% charged. Full charge is at ~5τ.", "Confusing 1τ with full charge"),
             wrong("3τ", "At 3τ it's about 95%. 5τ (99.3%) is the standard.", "Close but not standard"),
             wrong("10τ", "5τ (99.3%) is sufficient. 10τ is unnecessarily long.", "Overestimating")],
            ["1. 1τ = 63.2%", "2. 2τ = 86.5%", "3. 3τ = 95.0%",
             "4. 4τ = 98.2%", "5. 5τ = 99.3% (fully charged)"], "level_8_advanced"),
    ])

    return questions


def topic_9_lab():
    """Generate questions for Topic 9: Lab Skills."""
    questions = []

    # 9.1 Multimeter usage
    questions.extend([
        build_question(0, "To measure voltage across a resistor, how should you connect the multimeter?", "9.1", 2,
            [correct("In parallel across the resistor", "Voltmeters have very high internal resistance and must be connected in parallel.",
                     "Parallel for voltage, series for current"),
             wrong("In series with the resistor", "That's for measuring current, not voltage.", "Confusing with ammeter"),
             wrong("Disconnect the resistor first", "Measure voltage with the circuit running, probes in parallel.", "Unnecessary disconnection"),
             wrong("Touch one probe to the resistor", "You need both probes - one on each side of the resistor.", "Incomplete connection")],
            ["1. Set multimeter to V (voltage) mode",
             "2. Connect probes in PARALLEL across component",
             "3. Red to positive side, black to negative",
             "4. Read the display"], "level_9_lab"),

        build_question(0, "What setting should a multimeter be on to measure current?", "9.1", 2,
            [correct("A (Amps) or mA mode, connected in series", "The multimeter must be in current mode and inserted in series with the circuit.",
                     "Always start with the highest range to protect the meter"),
             wrong("V (Volts) mode, connected in parallel", "That's for voltage. Current requires A mode in series.", "Wrong mode"),
             wrong("Ω (Ohms) mode, connected in series", "That's for resistance (with circuit OFF). Use A mode for current.", "Wrong mode"),
             wrong("A mode, connected in parallel", "Right mode, wrong connection! Ammeter must be in SERIES.", "Right mode, wrong connection")],
            ["1. Set to A or mA mode",
             "2. Break the circuit at measurement point",
             "3. Insert meter IN SERIES",
             "4. Start with highest range, decrease as needed"], "level_9_lab"),

        build_question(0, "When measuring resistance with a multimeter, should the circuit be powered?", "9.1", 2,
            [correct("No - the circuit must be powered OFF", "The multimeter sends its own small current to measure resistance. External power can damage the meter.",
                     "Always turn off and disconnect power before measuring resistance"),
             wrong("Yes - the circuit must be powered ON", "Power must be OFF. The meter uses its own battery for resistance measurement.", "Incorrect - can damage meter"),
             wrong("It doesn't matter", "It matters! Power must be off to get accurate readings and protect the meter.", "Incorrect assumption"),
             wrong("Only for resistances over 1kΩ", "Power must be off regardless of resistance value.", "Incorrect conditional")],
            ["1. Turn circuit power OFF",
             "2. Disconnect component if possible",
             "3. Set multimeter to Ω mode",
             "4. Connect probes across the component"], "level_9_lab"),

        build_question(0, "What happens if you accidentally connect an ammeter in parallel across a voltage source?", "9.1", 3,
            [correct("It creates a short circuit - the ammeter may be damaged", "Ammeters have very low internal resistance, so connecting in parallel creates a near-short circuit with very high current.",
                     "Always connect ammeters in SERIES, never in parallel"),
             wrong("Nothing happens", "A parallel ammeter creates a dangerous short circuit!", "Underestimating the danger"),
             wrong("It reads the voltage", "It's not a voltmeter. It will try to pass maximum current and may blow a fuse.", "Wrong function"),
             wrong("It measures capacitance", "No. It creates a short circuit and may be damaged.", "Wrong concept")],
            ["1. Ammeter has near-zero internal resistance",
             "2. Parallel connection = short circuit",
             "3. Huge current flows through meter",
             "4. Fuse blows or meter is damaged"], "level_9_lab"),
    ])

    # 9.2 Breadboard circuits
    questions.extend([
        build_question(0, "On a standard breadboard, which rows are electrically connected?", "9.2", 2,
            [correct("Holes in the same row of the terminal strip (5-hole groups)", "Each row of 5 holes (a-e or f-j) is connected internally.",
                     "The center gap separates the two halves"),
             wrong("Holes in the same column", "Columns are not connected in the terminal strips (except power rails).", "Confusing row and column"),
             wrong("All holes are connected", "Only specific groups are connected. Breadboards have isolated row segments.", "Incorrect"),
             wrong("No holes are connected", "Holes within each 5-hole row group ARE connected internally.", "Incorrect")],
            ["1. Terminal strips: rows of 5 holes are connected",
             "2. Center gap separates left and right halves",
             "3. Power rails: long rows along edges (+ and -)",
             "4. Power rails run the length of the board"], "level_9_lab"),

        build_question(0, "What are the long rows along the edges of a breadboard used for?", "9.2", 1,
            [correct("Power supply connections (+ and - rails)", "The edge rails distribute power (V+ and ground) to the entire board.",
                     "Red line = positive, Blue/black line = ground"),
             wrong("Signal routing", "Edge rails are specifically for power distribution.", "Wrong purpose"),
             wrong("Component placement", "Components go in the terminal strips (middle area), not the power rails.", "Wrong area"),
             wrong("They are not connected", "Power rails ARE connected along their length.", "Incorrect")],
            ["1. Edge rails = power distribution",
             "2. Red stripe = positive voltage (V+)",
             "3. Blue/black stripe = ground (GND/0V)",
             "4. Connected along the full length of the rail"], "level_9_lab"),
    ])

    # 9.3 Circuit troubleshooting
    questions.extend([
        build_question(0, "A light bulb in a series circuit doesn't light up. What is the most likely problem?", "9.3", 2,
            [correct("An open circuit (broken connection) somewhere in the loop", "In series, a single break stops ALL current flow, so nothing works.",
                     "Series circuits have one path - any break stops everything"),
             wrong("Too much resistance", "Too much resistance would dim the bulb, not completely turn it off.", "Partial vs complete failure"),
             wrong("The battery is backwards", "A reversed battery would still light an incandescent bulb (current flows either way).", "Polarity doesn't matter for incandescent"),
             wrong("The bulb is too powerful", "A too-powerful bulb would still light, just dimly.", "Wrong diagnosis")],
            ["1. No light = no current flowing",
             "2. In series, one break stops all current",
             "3. Check all connections, wires, and components",
             "4. Use continuity mode on multimeter to find the break"], "level_9_lab"),

        build_question(0, "In a parallel circuit, one branch stops working but others continue. What does this indicate?", "9.3", 2,
            [correct("The failed branch has an open circuit (break)", "In parallel, each branch is independent. One branch failing doesn't affect others.",
                     "Parallel circuits are more reliable because branches are independent"),
             wrong("The battery is dying", "A dying battery would affect ALL branches, not just one.", "Would affect everything"),
             wrong("A short circuit in that branch", "A short would increase current and potentially affect the whole circuit or blow a fuse.", "Shorts affect the whole circuit"),
             wrong("The total resistance is too high", "High total R would affect all branches equally.", "Would affect all branches")],
            ["1. Parallel branches are independent",
             "2. One branch failure = open in that branch",
             "3. Other branches continue operating normally",
             "4. This is an advantage of parallel wiring"], "level_9_lab"),

        build_question(0, "You measure 0V across a resistor in a series circuit. What does this mean?", "9.3", 3,
            [correct("No current is flowing (open circuit elsewhere) OR the resistor is short-circuited", "0V across a resistor means either I=0 (open somewhere) or R=0 (shorted).",
                     "V=IR: if V=0, then either I=0 or R=0"),
             wrong("The resistor has infinite resistance", "Infinite R with current would give infinite V, not 0V.", "Opposite conclusion"),
             wrong("The circuit is working perfectly", "0V across a resistor in an active circuit indicates a problem.", "Missing the problem"),
             wrong("The battery is dead", "Possible but not the only explanation. The resistor could also be shorted.", "Too narrow")],
            ["1. V = IR across the resistor",
             "2. If V = 0: either I = 0 or R = 0",
             "3. I = 0: open circuit somewhere (no current flows)",
             "4. R = 0: resistor is shorted (wire across it)"], "level_9_lab"),
    ])

    return questions


def generate_all_questions():
    """
    Generate all questions and assign sequential IDs.

    Returns:
        list: All questions with proper IDs.
    """
    all_questions = []

    # Collect from all topic generators
    generators = [
        topic_1_fundamentals,
        topic_2_ohms_law,
        topic_3_power,
        topic_4_series,
        topic_5_parallel,
        topic_6_components,
        topic_7_kirchhoff,
        topic_8_advanced,
        topic_9_lab,
    ]

    for gen_func in generators:
        all_questions.extend(gen_func())

    # Assign sequential IDs
    for i, q in enumerate(all_questions, start=1):
        q["id"] = i

    return all_questions


def main():
    """Generate and save the question bank."""
    questions = generate_all_questions()

    output_path = Path(__file__).parent / "sample_questions.json"

    data = {"questions": questions}

    with open(output_path, "w") as f:
        json.dump(data, f, indent=2)

    # Print summary by topic
    topic_counts = {}
    for q in questions:
        tid = q["topic_id"]
        topic_counts[tid] = topic_counts.get(tid, 0) + 1

    print(f"\nGenerated {len(questions)} questions total\n")
    print("Questions per topic:")
    for tid in sorted(topic_counts.keys()):
        print(f"  {tid}: {topic_counts[tid]} questions")


if __name__ == "__main__":
    main()
