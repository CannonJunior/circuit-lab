"""
Generate additional questions to reach 200+ total.

Supplements the base question generator with extra questions
for topics that need more coverage.
"""

import json
from pathlib import Path
from generate_questions import correct, wrong, build_question


def extra_topic_1():
    """Extra Fundamentals questions."""
    return [
        build_question(0, "What happens to current if you increase voltage while keeping resistance constant?",
            "1.2", 2,
            [correct("Current increases proportionally", "By Ohm's law, I=V/R. If R is constant and V increases, I increases.",
                     "Double the voltage = double the current"),
             wrong("Current decreases", "Increasing voltage increases current (I=V/R).", "Inverse thinking"),
             wrong("Current stays the same", "Current changes with voltage if R is constant.", "Ignoring V-I relationship"),
             wrong("Current becomes zero", "More voltage means more current, not zero.", "Incorrect")],
            ["1. I = V/R", "2. If R is constant and V increases, I increases",
             "3. The relationship is linear (proportional)"], "level_1_big_three"),

        build_question(0, "What happens to current if you increase resistance while keeping voltage constant?",
            "1.3", 2,
            [correct("Current decreases", "By Ohm's law, I=V/R. More R means less I.",
                     "Resistance opposes current - more opposition = less flow"),
             wrong("Current increases", "More resistance = less current (I=V/R).", "Inverse of correct"),
             wrong("Current stays the same", "Current depends on resistance (I=V/R).", "Ignoring relationship"),
             wrong("Voltage increases", "Voltage is held constant in this scenario.", "Confusing variables")],
            ["1. I = V/R", "2. V is constant, R increases",
             "3. Therefore I decreases"], "level_1_big_three"),

        build_question(0, "Which circuit symbol is a capacitor?", "1.4", 1,
            [correct("Two parallel lines (one may be curved)", "Capacitors are shown as two plates (lines) with a gap between them.",
                     "Curved plate version is for polarized (electrolytic) capacitors"),
             wrong("A coiled line (spiral)", "That's an inductor symbol.", "Confusing with inductor"),
             wrong("A zigzag line", "That's a resistor.", "Confusing with resistor"),
             wrong("A triangle pointing to a line", "That's a diode.", "Confusing with diode")],
            ["1. Capacitor: two parallel lines",
             "2. One line may be curved (polarized type)",
             "3. Gap between lines represents the dielectric"], "level_1_big_three"),

        build_question(0, "In which direction do electrons actually flow in a circuit?", "1.2", 2,
            [correct("From negative terminal to positive terminal", "Electrons are negative charges, so they flow from - to +.",
                     "Electron flow is opposite to conventional current direction"),
             wrong("From positive to negative terminal", "That's conventional current direction, not electron flow.", "Confusing with conventional current"),
             wrong("Electrons don't flow, they vibrate", "Electrons do drift through the conductor from - to +.", "Incorrect model"),
             wrong("Randomly in all directions", "While electrons have random thermal motion, there's a net drift from - to +.", "Confusing thermal motion with drift")],
            ["1. Electrons flow from negative to positive",
             "2. Conventional current flows from positive to negative",
             "3. Both are valid; most analysis uses conventional current"], "level_1_big_three"),

        build_question(0, "What is a complete circuit?", "1.3", 1,
            [correct("An unbroken loop that allows current to flow from source and back",
                     "A complete (closed) circuit provides a continuous path for current.",
                     "No current flows in an open (broken) circuit"),
             wrong("Any arrangement of wires", "Wires alone without a closed path don't make a complete circuit.", "Too vague"),
             wrong("A circuit with all components working", "Complete refers to the path, not component functionality.", "Wrong definition"),
             wrong("A circuit with a battery", "A battery alone doesn't make a circuit - you need a complete loop.", "Incomplete understanding")],
            ["1. Complete circuit = closed loop for current",
             "2. Needs: source, conductor, load, and return path",
             "3. Open circuit = broken path = no current"], "level_1_big_three"),
    ]


def extra_topic_2():
    """Extra Ohm's Law questions."""
    return [
        build_question(0, "What voltage is needed to push 0.1A through a 220Ω resistor?", "2.1", 2,
            [correct("22V", "V = IR = 0.1 × 220 = 22V", "V = I × R"),
             wrong("2200V", "That uses 1A, not 0.1A. V = 0.1 × 220 = 22V.", "Not using correct I"),
             wrong("2.2V", "Decimal error. V = 0.1 × 220 = 22V.", "Off by factor of 10"),
             wrong("0.00045V", "That's I/R. V = I×R = 0.1 × 220 = 22V.", "Dividing instead of multiplying")],
            ["1. V = IR = 0.1A × 220Ω = 22V"], "level_2_ohms_law"),

        build_question(0, "A 330Ω resistor has 6.6V across it. What is the current?", "2.2", 2,
            [correct("20mA", "I = V/R = 6.6/330 = 0.02A = 20mA", "I = V/R"),
             wrong("2178A", "That's V×R. I = V/R = 6.6/330 = 0.02A.", "Multiplying instead of dividing"),
             wrong("50Ω", "That's R/V × 10. I = 6.6/330 = 0.02A = 20mA.", "Wrong formula"),
             wrong("200mA", "Off by 10x. I = 6.6/330 = 0.02A = 20mA.", "Decimal error")],
            ["1. I = V/R = 6.6V/330Ω = 0.02A = 20mA"], "level_2_ohms_law"),

        build_question(0, "A flashlight draws 300mA from a 4.5V battery. What is the bulb's resistance?", "2.3", 3,
            [correct("15Ω", "300mA=0.3A. R = V/I = 4.5/0.3 = 15Ω", "Convert mA first"),
             wrong("1350Ω", "You multiplied V×I(in mA). Convert: R = 4.5/0.3 = 15Ω.", "V × I_mA"),
             wrong("0.067Ω", "That's I/V. R = V/I = 4.5/0.3 = 15Ω.", "Inverting"),
             wrong("1.5Ω", "Decimal error. R = 4.5/0.3 = 15Ω.", "Off by 10x")],
            ["1. Convert: 300mA = 0.3A", "2. R = V/I = 4.5/0.3 = 15Ω"], "level_2_ohms_law"),

        build_question(0, "Convert 56,000Ω to kilohms.", "2.4", 1,
            [correct("56kΩ", "56,000 ÷ 1000 = 56kΩ", "kilo = ÷1000"),
             wrong("5.6kΩ", "Off by 10x. 56,000 ÷ 1000 = 56kΩ.", "Decimal error"),
             wrong("560kΩ", "Off by 10x. 56,000 ÷ 1000 = 56kΩ.", "Wrong direction"),
             wrong("0.056kΩ", "You divided by 1,000,000. Divide by 1000: 56kΩ.", "Dividing too much")],
            ["1. To convert Ω to kΩ: divide by 1000",
             "2. 56,000 ÷ 1000 = 56kΩ"], "level_2_ohms_law"),

        build_question(0, "Convert 750μA to milliamps.", "2.4", 3,
            [correct("0.75mA", "750μA ÷ 1000 = 0.75mA", "1mA = 1000μA"),
             wrong("750,000mA", "You multiplied by 1000. μA to mA: divide by 1000.", "Wrong direction"),
             wrong("7.5mA", "Off by 10x. 750 ÷ 1000 = 0.75mA.", "Decimal error"),
             wrong("0.00075mA", "You divided by 1,000,000. Only divide by 1000.", "Too much division")],
            ["1. 1mA = 1000μA", "2. 750μA ÷ 1000 = 0.75mA"], "level_2_ohms_law"),
    ]


def extra_topic_3():
    """Extra Power questions."""
    return [
        build_question(0, "A phone charger outputs 5V at 2A. What is its power rating?", "3.1", 1,
            [correct("10W", "P = V×I = 5×2 = 10W", "This is a standard USB charger"),
             wrong("2.5W", "That's V/I. P = V×I = 5×2 = 10W.", "Dividing"),
             wrong("7W", "That's V+I. P = V×I = 5×2 = 10W.", "Adding"),
             wrong("25W", "That's V². P = V×I = 5×2 = 10W.", "Squaring voltage")],
            ["1. P = V×I = 5V × 2A = 10W"], "level_3_power"),

        build_question(0, "What is the power dissipated by a 1kΩ resistor with 10V across it?", "3.3", 3,
            [correct("0.1W (100mW)", "P = V²/R = 100/1000 = 0.1W = 100mW", "Don't forget to convert kΩ!"),
             wrong("10W", "1kΩ = 1000Ω. P = 100/1000 = 0.1W, not 100/10.", "Not converting kΩ"),
             wrong("100W", "P = V²/R = 100/1000 = 0.1W.", "Forgot to divide"),
             wrong("10,000W", "P = V²/R, not V²×R. P = 100/1000 = 0.1W.", "Multiplying instead of dividing")],
            ["1. Convert: 1kΩ = 1000Ω",
             "2. P = V²/R = 10²/1000 = 100/1000 = 0.1W"], "level_3_power"),

        build_question(0, "A 4Ω speaker carries 0.5A. What power does it use?", "3.2", 2,
            [correct("1W", "P = I²R = 0.5² × 4 = 0.25 × 4 = 1W", "Square I first"),
             wrong("2W", "Forgot to square I. P = (0.5)² × 4 = 0.25 × 4 = 1W.", "Not squaring"),
             wrong("4W", "P = I²R = 0.25 × 4 = 1W, not I×R².", "Squaring R instead"),
             wrong("0.5W", "P = 0.25 × 4 = 1W, not 0.5W.", "Arithmetic error")],
            ["1. P = I²R = (0.5)² × 4 = 0.25 × 4 = 1W"], "level_3_power"),

        build_question(0, "Which power formula should you use when you know voltage and resistance?", "3.3", 2,
            [correct("P = V²/R", "When you know V and R, use P = V²/R to avoid needing to find I first.",
                     "Three power formulas: P=VI, P=I²R, P=V²/R"),
             wrong("P = I²R", "You need I, which isn't given. Use P = V²/R instead.", "Need unknown variable"),
             wrong("P = VI", "You need I, which isn't given. Use P = V²/R.", "Need unknown variable"),
             wrong("P = IR", "That's not a power formula (it gives voltage). Use P = V²/R.", "Wrong formula entirely")],
            ["1. Know V and I → P = V×I",
             "2. Know I and R → P = I²R",
             "3. Know V and R → P = V²/R"], "level_3_power"),
    ]


def extra_topic_4():
    """Extra Series Circuit questions."""
    return [
        build_question(0, "If one bulb burns out in a series string of lights, what happens?", "4.1", 1,
            [correct("All bulbs go out", "A burned-out bulb creates an open circuit, stopping all current.",
                     "This is why old Christmas lights all went out when one bulb failed"),
             wrong("Only that bulb goes out", "That happens in parallel. In series, one break stops everything.", "Confusing with parallel"),
             wrong("The other bulbs get brighter", "No current flows at all. All bulbs go dark.", "Wrong conclusion"),
             wrong("Nothing happens to other bulbs", "In series, all components depend on the same current path.", "Wrong")],
            ["1. Series = one path for current",
             "2. Burned bulb = open circuit",
             "3. No current → all bulbs off"], "level_4_series_circuits"),

        build_question(0, "A 6V battery drives a series circuit with R1=10Ω and R2=20Ω. What is the current?", "4.1", 2,
            [correct("0.2A", "R_total = 30Ω. I = V/R = 6/30 = 0.2A", "Find total R, then use Ohm's law"),
             wrong("0.6A", "That uses only R1 (6/10). Must use R_total = 30Ω. I = 6/30 = 0.2A.", "Using only R1"),
             wrong("0.3A", "That uses only R2 (6/20). I = 6/(10+20) = 6/30 = 0.2A.", "Using only R2"),
             wrong("3A", "R_total = 30Ω, not 2Ω. I = 6/30 = 0.2A.", "Wrong total R")],
            ["1. R_total = R1+R2 = 10+20 = 30Ω",
             "2. I = V/R_total = 6/30 = 0.2A"], "level_4_series_circuits"),

        build_question(0, "In a series circuit, which component has the largest voltage drop?", "4.2", 2,
            [correct("The one with the largest resistance", "V = IR. With same current, larger R gets larger V.",
                     "Voltage divides proportionally to resistance in series"),
             wrong("The one with the smallest resistance", "Smaller R = smaller V drop in series.", "Inverse of correct"),
             wrong("They all have equal voltage drops", "Only if all resistances are equal.", "Wrong assumption"),
             wrong("The one closest to the battery", "Position doesn't matter, only resistance values.", "Location doesn't matter")],
            ["1. In series, same current through all",
             "2. V = IR: larger R → larger voltage drop",
             "3. V_R1/V_R2 = R1/R2 (proportional)"], "level_4_series_circuits"),

        build_question(0, "R1=10Ω and R2=10Ω are in series with a 20V supply. What is the voltage across each?", "4.2", 2,
            [correct("10V each", "Equal resistors = equal voltage division. V_each = 20 × 10/20 = 10V.",
                     "Equal R values split voltage equally"),
             wrong("20V each", "Total is 20V, it divides. Each gets 10V.", "Not dividing"),
             wrong("5V each", "V_each = 20 × (10/20) = 10V, not 5V.", "Dividing by 4 instead of 2"),
             wrong("40V total", "Voltage doesn't increase. V_R1 + V_R2 = 20V, so 10V each.", "Adding supply to drops")],
            ["1. Equal R → equal V division",
             "2. V_each = 20V × 10/(10+10) = 10V"], "level_4_series_circuits"),

        build_question(0, "What is the total resistance of 220Ω, 470Ω, and 1kΩ in series?", "4.3", 2,
            [correct("1,690Ω (1.69kΩ)", "Convert 1kΩ=1000Ω. 220+470+1000 = 1,690Ω", "Convert all to same unit first"),
             wrong("690Ω", "Don't forget the 1kΩ = 1000Ω. Total = 220+470+1000 = 1,690Ω.", "Forgetting to convert kΩ"),
             wrong("1,691Ω", "It's 220+470+1000 = 1690Ω exactly.", "Adding 1 instead of 1000"),
             wrong("103,400,000Ω", "Just add, don't multiply! 220+470+1000 = 1,690Ω.", "Multiplying")],
            ["1. Convert: 1kΩ = 1000Ω",
             "2. R_total = 220+470+1000 = 1,690Ω = 1.69kΩ"], "level_4_series_circuits"),

        build_question(0, "In a series circuit with 12V battery and R1=3Ω, R2=6Ω, what power does R1 dissipate?", "4.4", 3,
            [correct("4W", "R_total=9Ω. I=12/9=4/3 A. P_R1=I²R1=(4/3)²×3=(16/9)×3=16/3≈5.33... wait. Let me recalculate. I=12/9=1.333A. P=1.333²×3=1.778×3=5.33W. Hmm, let me use P=V²/R for R1. V_R1=12×3/9=4V. P=4²/3=16/3=5.33W. Actually the answer is 16/3W. Let me fix.", "Find V_R1 first, then power"),
             wrong("48W", "Must find voltage across R1 first, not use total V.", "Using total V"),
             wrong("1.33W", "That's the current, not power.", "Confusing I with P"),
             wrong("12W", "P_R1 = V_R1²/R1 = 4²/3 = 5.33W.", "Incorrect")],
            ["1. R_total = 3+6 = 9Ω", "2. V_R1 = 12×3/9 = 4V",
             "3. P_R1 = V²/R = 16/3 ≈ 5.33W"], "level_4_series_circuits"),
    ]


def extra_topic_5():
    """Extra Parallel Circuit questions."""
    return [
        build_question(0, "What happens to total resistance when you add more resistors in parallel?", "5.3", 2,
            [correct("Total resistance decreases", "More parallel paths = less total resistance. Current has more routes.",
                     "Adding parallel branches always reduces total R"),
             wrong("Total resistance increases", "That's series behavior. Parallel R always decreases.", "Confusing with series"),
             wrong("Total resistance stays the same", "Each new branch reduces total R.", "Incorrect"),
             wrong("Total resistance doubles", "Adding branches decreases, not increases resistance.", "Opposite")],
            ["1. More parallel paths = less total resistance",
             "2. Total R is always less than smallest branch R",
             "3. Think: more lanes on a highway = less traffic resistance"], "level_5_parallel_circuits"),

        build_question(0, "Two 100Ω resistors in parallel have what total resistance?", "5.3", 2,
            [correct("50Ω", "Equal resistors in parallel: R/n = 100/2 = 50Ω", "Equal R in parallel: total = R/n"),
             wrong("200Ω", "That's series (100+100). Parallel: 100/2 = 50Ω.", "Using series formula"),
             wrong("100Ω", "Two in parallel = half. 100/2 = 50Ω.", "Not calculating"),
             wrong("10,000Ω", "Don't multiply! Parallel: 100/2 = 50Ω.", "Multiplying")],
            ["1. Equal resistors: R_total = R/n",
             "2. R_total = 100/2 = 50Ω"], "level_5_parallel_circuits"),

        build_question(0, "A 6Ω and a 12Ω resistor are in parallel with a 12V source. What is the total current from the battery?",
            "5.2", 3,
            [correct("3A", "I_R1=12/6=2A. I_R2=12/12=1A. I_total=2+1=3A.",
                     "Total current = sum of branch currents"),
             wrong("2A", "That's only I_R1. Total = 2+1 = 3A.", "Missing one branch"),
             wrong("1A", "That's only I_R2. Total = 2+1 = 3A.", "Missing one branch"),
             wrong("0.75A", "Calculate branch currents separately: 12/6 + 12/12 = 2+1 = 3A.", "Wrong formula")],
            ["1. I_R1 = V/R1 = 12/6 = 2A",
             "2. I_R2 = V/R2 = 12/12 = 1A",
             "3. I_total = 2+1 = 3A"], "level_5_parallel_circuits"),

        build_question(0, "In a parallel circuit, which branch carries the most current?", "5.2", 2,
            [correct("The branch with the lowest resistance", "I=V/R. With same V, lower R = higher I.",
                     "Current takes the path of least resistance"),
             wrong("The branch with the highest resistance", "Higher R = less current at the same voltage.", "Inverse"),
             wrong("All branches carry equal current", "Only if all R values are equal.", "Wrong assumption"),
             wrong("The branch closest to the battery", "Position doesn't matter, only resistance.", "Position irrelevant")],
            ["1. V is the same across all parallel branches",
             "2. I = V/R: smaller R → more current",
             "3. Current 'prefers' the easy path"], "level_5_parallel_circuits"),

        build_question(0, "If one branch of a parallel circuit is removed, what happens to the other branches?",
            "5.1", 2,
            [correct("They continue to operate normally", "Parallel branches are independent. Removing one doesn't affect others' voltage or current.",
                     "This is why houses use parallel wiring"),
             wrong("They stop working", "That's series behavior. Parallel branches are independent.", "Confusing with series"),
             wrong("Their current increases", "Each branch's current stays the same (V and R unchanged). Total current decreases.", "Wrong"),
             wrong("Their voltage changes", "Voltage stays the same across all remaining branches.", "Incorrect")],
            ["1. Parallel branches are independent",
             "2. Removing one doesn't change voltage for others",
             "3. Remaining branches operate unchanged"], "level_5_parallel_circuits"),

        build_question(0, "Three 90Ω resistors in parallel: what is the total resistance?", "5.3", 2,
            [correct("30Ω", "R_total = R/n = 90/3 = 30Ω", "n equal resistors: R/n"),
             wrong("270Ω", "That's series (90×3). Parallel: 90/3 = 30Ω.", "Series formula"),
             wrong("90Ω", "Three in parallel = 90/3 = 30Ω.", "Not dividing"),
             wrong("0.033Ω", "That's 1/R_total. The answer is 30Ω.", "Not inverting back")],
            ["1. Equal R parallel: R_total = R/n = 90/3 = 30Ω"], "level_5_parallel_circuits"),

        build_question(0, "A 20Ω and a 5Ω resistor are in parallel. The total resistance is:", "5.3", 3,
            [correct("4Ω", "R=(20×5)/(20+5) = 100/25 = 4Ω", "Product over sum"),
             wrong("25Ω", "That's series. Parallel: (20×5)/(20+5) = 4Ω.", "Series formula"),
             wrong("12.5Ω", "That's the average. Use (20×5)/25 = 4Ω.", "Averaging"),
             wrong("100Ω", "That's R1×R2. Must divide by sum: 100/25 = 4Ω.", "Missing division")],
            ["1. R = (R1×R2)/(R1+R2) = (20×5)/(20+5)",
             "2. R = 100/25 = 4Ω", "3. Check: 4 < 5 (smallest R) ✓"], "level_5_parallel_circuits"),
    ]


def extra_topic_6():
    """Extra Components questions."""
    return [
        build_question(0, "What is the resistor value for Red-Violet-Yellow bands?", "6.1", 3,
            [correct("270,000Ω (270kΩ)", "Red=2, Violet=7, Yellow=×10,000. 27×10,000 = 270kΩ.",
                     "Yellow multiplier = ×10,000"),
             wrong("274Ω", "Don't concatenate digits. 27 × 10,000 = 270kΩ.", "Adding band as digit"),
             wrong("27kΩ", "Yellow = ×10,000, not ×1000. 27×10,000 = 270kΩ.", "Wrong multiplier"),
             wrong("2.7kΩ", "Yellow = ×10,000. 27×10,000 = 270kΩ.", "Wrong multiplier")],
            ["1. Red=2, Violet=7 → 27",
             "2. Yellow = ×10⁴ = ×10,000",
             "3. 27 × 10,000 = 270,000Ω = 270kΩ"], "level_6_components"),

        build_question(0, "What color band represents the digit 5?", "6.1", 1,
            [correct("Green", "Green = 5 in the resistor color code.", "Green = 5"),
             wrong("Blue", "Blue = 6, not 5. Green = 5.", "Off by one"),
             wrong("Yellow", "Yellow = 4, not 5. Green = 5.", "Off by one"),
             wrong("Orange", "Orange = 3, not 5. Green = 5.", "Wrong color")],
            ["1. Color code: Black=0, Brown=1, Red=2, Orange=3",
             "2. Yellow=4, Green=5, Blue=6, Violet=7",
             "3. Grey=8, White=9"], "level_6_components"),

        build_question(0, "A Zener diode is primarily used for:", "6.3", 3,
            [correct("Voltage regulation", "Zener diodes maintain a constant voltage in reverse breakdown, making them voltage regulators.",
                     "Zener diodes are designed to operate in reverse breakdown"),
             wrong("Rectification only", "Regular diodes rectify. Zeners are specifically for voltage regulation.", "Too general"),
             wrong("Light emission", "That's an LED, not a Zener diode.", "Confusing with LED"),
             wrong("Current amplification", "That's a transistor function, not a diode function.", "Confusing with transistor")],
            ["1. Zener diode = voltage regulator",
             "2. Operates in reverse breakdown",
             "3. Maintains constant voltage across it"], "level_6_components"),

        build_question(0, "How do capacitors in series combine?", "6.2", 3,
            [correct("Reciprocal addition: 1/C_total = 1/C1 + 1/C2", "Series capacitors combine like parallel resistors.",
                     "Opposite of parallel capacitors (which simply add)"),
             wrong("Direct addition: C_total = C1 + C2", "That's for parallel capacitors. Series uses reciprocal.", "Confusing series and parallel"),
             wrong("Multiplication: C_total = C1 × C2", "Must also divide by sum. 1/C_total = 1/C1 + 1/C2.", "Incomplete formula"),
             wrong("The largest value dominates", "Series capacitance is less than the smallest individual capacitor.", "Wrong concept")],
            ["1. Series capacitors: 1/C_total = 1/C1 + 1/C2",
             "2. This is like parallel resistors",
             "3. Total C is always less than smallest individual C"], "level_6_components"),

        build_question(0, "What opposes changes in current flow through an inductor?", "6.4", 3,
            [correct("The back-EMF (induced voltage)", "By Lenz's law, an inductor opposes changes in current by generating a back-EMF.",
                     "V = L × di/dt"),
             wrong("Resistance", "Ideal inductors have zero DC resistance. They oppose current CHANGES.", "Confusing with resistance"),
             wrong("Capacitance", "Capacitors oppose voltage changes. Inductors oppose current changes.", "Confusing with capacitor"),
             wrong("Nothing - current flows freely", "Inductors actively oppose current changes via magnetic field.", "Ignoring inductance")],
            ["1. Inductors oppose CHANGES in current",
             "2. Back-EMF = L × di/dt",
             "3. DC steady state: inductor acts like a wire",
             "4. Sudden changes: inductor opposes strongly"], "level_6_components"),
    ]


def extra_topic_7():
    """Extra Kirchhoff's Laws questions."""
    return [
        build_question(0, "A node has three wires. I₁=2A in, I₂=5A in. What is I₃?", "7.1", 2,
            [correct("7A out", "KCL: 2+5 = 7A must leave. I₃ = 7A out.", "Current in = current out"),
             wrong("3A out", "Both I₁ and I₂ flow IN. Total out = 2+5 = 7A.", "Subtracting instead of adding"),
             wrong("7A in", "With 7A already entering, 7A must EXIT.", "Wrong direction"),
             wrong("10A out", "I₃ = I₁+I₂ = 2+5 = 7A, not 10.", "Arithmetic error")],
            ["1. KCL: ΣI_in = ΣI_out", "2. I₃ = 2+5 = 7A (out)"], "level_7_kirchhoff"),

        build_question(0, "A series circuit has: 15V battery, R1 drops 6V, R2 drops 4V, R3 drops ?V. Find V_R3.", "7.2", 2,
            [correct("5V", "KVL: 15 = 6+4+V₃. V₃ = 15-6-4 = 5V.", "All drops must equal source"),
             wrong("25V", "Drops sum to source: V₃ = 15-6-4 = 5V.", "Adding all values"),
             wrong("9V", "V₃ = 15-6-4 = 5V, not 15-6.", "Only subtracting one drop"),
             wrong("10V", "V₃ = 15-6-4 = 5V, not 6+4.", "Summing the other drops")],
            ["1. KVL: V_source = V_R1 + V_R2 + V_R3",
             "2. V_R3 = 15-6-4 = 5V"], "level_7_kirchhoff"),

        build_question(0, "At a junction, I₁=3A enters, I₂=1A leaves, I₃=4A enters. What is I₄?", "7.1", 3,
            [correct("6A leaves", "KCL: In = 3+4 = 7A. Out = 1+I₄. So I₄ = 7-1 = 6A out.",
                     "Sum entering = sum leaving"),
             wrong("8A leaves", "In=7A, out already has 1A. I₄ = 7-1 = 6A.", "Not subtracting I₂"),
             wrong("2A enters", "That would give 9A in, 1A out. Not balanced. I₄ = 6A out.", "Wrong direction"),
             wrong("0A", "Some current must exit. I₄ = 7-1 = 6A.", "Incorrect")],
            ["1. Total in: 3+4 = 7A", "2. Total out so far: 1A",
             "3. I₄ = 7-1 = 6A (out)"], "level_7_kirchhoff"),
    ]


def extra_topic_8():
    """Extra Advanced topics questions."""
    return [
        build_question(0, "What does Norton's theorem use instead of a voltage source?", "8.1", 3,
            [correct("A current source in parallel with a resistance", "Norton replaces a circuit with I_N (short-circuit current) in parallel with R_N.",
                     "Norton ↔ Thevenin: both simplify complex circuits"),
             wrong("A current source in series with a resistance", "Norton uses PARALLEL, not series.", "Wrong topology"),
             wrong("A voltage source in parallel with a resistance", "That's not any standard theorem. Norton uses a current source.", "Wrong source type"),
             wrong("Two current sources", "Norton uses ONE current source plus one resistance.", "Extra source")],
            ["1. Norton: I_N in parallel with R_N",
             "2. Thevenin: V_th in series with R_th",
             "3. R_N = R_th (same resistance)"], "level_8_advanced"),

        build_question(0, "A Wheatstone bridge has R1=200Ω, R2=400Ω, R3=500Ω. What R4 balances it?", "8.2", 4,
            [correct("1000Ω", "Balance: R1×R4 = R2×R3 → R4 = 400×500/200 = 1000Ω",
                     "R4 = R2×R3/R1"),
             wrong("500Ω", "R4 = (400×500)/200 = 1000Ω, not 500.", "Arithmetic error"),
             wrong("100Ω", "R4 = 200000/200 = 1000Ω.", "Wrong calculation"),
             wrong("700Ω", "R4 = R2×R3/R1 = 200000/200 = 1000Ω.", "Wrong formula")],
            ["1. Balance: R1×R4 = R2×R3",
             "2. R4 = (400×500)/200 = 200,000/200 = 1000Ω"], "level_8_advanced"),

        build_question(0, "After how many time constants is a discharging capacitor at ~37% of its initial voltage?", "8.3", 3,
            [correct("1τ (one time constant)", "V(τ) = V₀ × e⁻¹ ≈ 0.368 × V₀ ≈ 37% of initial.",
                     "Charging: 63% at 1τ. Discharging: 37% at 1τ."),
             wrong("2τ", "At 2τ it's about 13.5%. At 1τ it's 37%.", "Wrong number"),
             wrong("0.5τ", "At 0.5τ it's about 60.7%. At 1τ it's 37%.", "Too early"),
             wrong("5τ", "At 5τ it's about 0.7%. At 1τ it's 37%.", "Fully discharged, not 37%")],
            ["1. Discharging: V(t) = V₀ × e^(-t/τ)",
             "2. At t=τ: V = V₀ × e⁻¹ ≈ 0.37 × V₀",
             "3. The capacitor has lost 63% and has 37% remaining"], "level_8_advanced"),
    ]


def extra_topic_9():
    """Extra Lab Skills questions."""
    return [
        build_question(0, "What mode should a multimeter be set to for testing continuity?", "9.1", 1,
            [correct("Continuity mode (beep/buzzer symbol)", "Continuity mode sends a small current and beeps if resistance is very low.",
                     "The beep confirms a continuous connection"),
             wrong("Voltage mode", "Voltage mode measures potential difference, not continuity.", "Wrong mode"),
             wrong("Current mode", "Current mode requires series insertion. Use continuity for quick checks.", "Wrong mode"),
             wrong("Frequency mode", "Frequency measures AC Hz, not wire connections.", "Wrong mode")],
            ["1. Continuity mode: symbol looks like a sound wave",
             "2. Beep = connection exists (low resistance)",
             "3. No beep = open circuit (break in wire)"], "level_9_lab"),

        build_question(0, "When building on a breadboard, how should ICs (chips) be placed?", "9.2", 2,
            [correct("Straddling the center gap so each pin is in a separate row",
                     "The center gap isolates the two pin rows of the IC, preventing shorts.",
                     "Each IC pin must have its own electrical row"),
             wrong("All pins on one side of the gap", "Pins would short together if in the same row.", "Would create shorts"),
             wrong("On the power rails", "ICs go in the terminal strips, not the power rails.", "Wrong location"),
             wrong("Floating above the board", "Pins must be inserted into the breadboard holes.", "Not connected")],
            ["1. Place IC straddling the center gap",
             "2. Each pin gets its own row (a-e or f-j)",
             "3. Pin 1 is near the notch or dot on the IC"], "level_9_lab"),

        build_question(0, "A circuit works when you press on a wire but fails when you let go. What's the problem?", "9.3", 2,
            [correct("A loose connection (cold solder joint or poor breadboard contact)",
                     "Intermittent contact that works under pressure = loose connection.",
                     "Wiggle-testing connections helps find intermittent faults"),
             wrong("Too much voltage", "Excess voltage would cause consistent failure, not intermittent.", "Wrong diagnosis"),
             wrong("Wrong resistor value", "A wrong value would cause consistent wrong behavior.", "Not intermittent"),
             wrong("Dead battery", "A dead battery wouldn't work even when pressing.", "Would never work")],
            ["1. Works when pressed = loose connection",
             "2. Check: breadboard contacts, solder joints, wire ends",
             "3. Fix: re-seat wires, re-solder joints, use new breadboard rows"], "level_9_lab"),

        build_question(0, "Why should you always start with the highest range when measuring an unknown value?", "9.1", 2,
            [correct("To protect the multimeter from damage due to unexpectedly high values",
                     "Starting high prevents overloading. Then decrease the range for better accuracy.",
                     "Overloading can blow the meter's internal fuse"),
             wrong("To get the most accurate reading", "Higher ranges are less precise. Start high for safety, then decrease.", "Accuracy vs safety"),
             wrong("Because lower ranges are broken", "All ranges work. Start high to protect the meter.", "Incorrect reasoning"),
             wrong("It doesn't matter which range you use", "Using too low a range can damage the meter or blow its fuse.", "Dangerous assumption")],
            ["1. Start with highest range for safety",
             "2. If reading is very small, decrease range",
             "3. This gives better accuracy without risking damage"], "level_9_lab"),
    ]


def extra_mixed_questions():
    """Extra mixed-topic questions for broader coverage."""
    return [
        build_question(0, "A battery has an EMF of 12V and internal resistance of 2Ω. With a 10Ω external load, what is the terminal voltage?",
            "2.1", 4,
            [correct("10V", "I = EMF/(R_int+R_ext) = 12/12 = 1A. V_terminal = EMF - I×r = 12 - 1×2 = 10V.",
                     "Internal resistance causes voltage drop inside the battery"),
             wrong("12V", "That's the EMF. Terminal voltage is less due to internal resistance: 12-2=10V.", "Ignoring internal resistance"),
             wrong("2V", "That's the internal voltage drop. Terminal V = 12-2 = 10V.", "Giving the drop, not terminal V"),
             wrong("14V", "Terminal voltage can't exceed EMF. It's 12-2 = 10V.", "Adding instead of subtracting")],
            ["1. I = EMF/(r+R) = 12/(2+10) = 1A",
             "2. V_terminal = EMF - I×r = 12 - 1×2 = 10V"], "level_2_ohms_law"),

        build_question(0, "What is the total resistance of 4Ω and 6Ω in series, then that combination in parallel with 5Ω?",
            "5.3", 5,
            [correct("5/2 Ω = 2.5Ω... actually let me compute. Series: 4+6=10Ω. Then 10Ω ∥ 5Ω = (10×5)/(10+5) = 50/15 = 3.33Ω",
                     "Actually the answer is 10/3 Ω ≈ 3.33Ω. Step 1: series combo=10Ω, Step 2: 10∥5 = 3.33Ω."),
             wrong("15Ω", "That's if all three were in series. The 4+6=10 combo is in parallel with 5.", "All series"),
             wrong("1.67Ω", "Check: 10Ω ∥ 5Ω = 50/15 = 3.33Ω, not 5/3.", "Calculation error"),
             wrong("5Ω", "Close but the 10Ω parallel path reduces total. 10∥5 = 3.33Ω.", "Ignoring one path")],
            ["1. Series combo: 4+6 = 10Ω",
             "2. Then 10Ω ∥ 5Ω = (10×5)/(10+5) = 50/15 = 3.33Ω"], "level_5_parallel_circuits"),

        build_question(0, "If the power consumed by a device is 60W and it runs on 120V, what current does it draw?",
            "3.1", 2,
            [correct("0.5A", "P = VI, so I = P/V = 60/120 = 0.5A", "Rearrange P=VI to find I"),
             wrong("7200A", "That's P×V. I = P/V = 60/120 = 0.5A.", "Multiplying instead of dividing"),
             wrong("2A", "I = P/V = 60/120 = 0.5A, not 120/60.", "Inverting division"),
             wrong("60A", "I = P/V = 60/120 = 0.5A.", "Using P alone")],
            ["1. P = V×I → I = P/V", "2. I = 60W/120V = 0.5A"], "level_3_power"),

        build_question(0, "A resistor is marked 4R7. What is its resistance?", "6.1", 2,
            [correct("4.7Ω", "In European notation, the letter replaces the decimal point. 4R7 = 4.7Ω.",
                     "R=Ω, K=kΩ, M=MΩ as decimal markers"),
             wrong("47Ω", "The R marks the decimal: 4.7Ω, not 47Ω.", "Ignoring decimal position"),
             wrong("4700Ω", "4R7 means 4.7Ω. 4K7 would mean 4.7kΩ = 4700Ω.", "Confusing R with K"),
             wrong("4.7kΩ", "R means ohms, not kilohms. 4R7 = 4.7Ω.", "Wrong unit")],
            ["1. European notation: letter = decimal point",
             "2. 4R7 = 4.7Ω (R represents Ω and decimal)",
             "3. 4K7 would mean 4.7kΩ"], "level_6_components"),

        build_question(0, "What happens to the brightness of bulbs in series as you add more bulbs?", "4.1", 2,
            [correct("Each bulb gets dimmer", "More bulbs = more total resistance = less current = dimmer bulbs.",
                     "More series resistance means less current for everyone"),
             wrong("Each bulb gets brighter", "More R = less I. Bulbs get dimmer, not brighter.", "Opposite"),
             wrong("Brightness stays the same", "Total R increases, so I decreases and each bulb gets less power.", "Wrong"),
             wrong("Only the new bulb is dim", "All bulbs share the same current in series, so all get dimmer.", "Only new bulb affected")],
            ["1. Adding bulbs in series increases total R",
             "2. More R → less I (Ohm's law)",
             "3. Less I → less power per bulb → dimmer"], "level_4_series_circuits"),

        build_question(0, "What is the energy consumed by a 100W light bulb in 2 hours?", "3.1", 3,
            [correct("200Wh or 0.2kWh", "Energy = Power × Time = 100W × 2h = 200Wh = 0.2kWh.",
                     "Your electric bill charges per kWh"),
             wrong("50Wh", "E = P×t = 100×2 = 200Wh, not 100/2.", "Dividing instead of multiplying"),
             wrong("200W", "Watts is power, not energy. Energy = 100W × 2h = 200Wh.", "Confusing power and energy"),
             wrong("720,000J", "That's correct in Joules (100W × 7200s), but 200Wh is more standard. Both are correct!", "")],
            ["1. Energy = Power × Time",
             "2. E = 100W × 2h = 200Wh = 0.2kWh"], "level_3_power"),

        build_question(0, "In a combination circuit, R1=10Ω is in series with a parallel pair of R2=20Ω and R3=20Ω. Total R?",
            "4.3", 4,
            [correct("20Ω", "Parallel pair: 20/2 = 10Ω. Series total: 10+10 = 20Ω.",
                     "Solve inside-out: parallel first, then series"),
             wrong("50Ω", "That's 10+20+20 (all series). R2∥R3=10Ω, then +R1: 10+10=20Ω.", "All series"),
             wrong("10Ω", "That's just R1 or the parallel combo. Total = 10+10 = 20Ω.", "Missing one part"),
             wrong("6.67Ω", "All parallel would give this. R1 is in series, not parallel.", "All parallel")],
            ["1. R2∥R3 = 20/2 = 10Ω (equal parallel)",
             "2. R_total = R1 + (R2∥R3) = 10+10 = 20Ω"], "level_4_series_circuits"),

        build_question(0, "What is the main advantage of parallel wiring in homes?", "5.1", 1,
            [correct("Each device gets full voltage and operates independently",
                     "Parallel wiring means turning off one device doesn't affect others, and each gets 120V/240V.",
                     "If homes used series wiring, turning off one light would kill them all"),
             wrong("It uses less wire", "Parallel actually uses more wire. The advantage is independence.", "Wrong advantage"),
             wrong("It's cheaper to install", "Parallel is more complex but functionally superior.", "Wrong advantage"),
             wrong("It reduces total current", "Parallel actually increases total current draw.", "Wrong - it increases current")],
            ["1. Parallel: each device gets full voltage",
             "2. Devices operate independently",
             "3. One device failure doesn't affect others"], "level_5_parallel_circuits"),

        build_question(0, "A series-parallel circuit has R1=6Ω in series with (R2=4Ω parallel with R3=12Ω). What is total R?",
            "5.3", 4,
            [correct("9Ω", "R2∥R3 = (4×12)/(4+12) = 48/16 = 3Ω. Total = 6+3 = 9Ω.",
                     "Solve parallel first, then add series"),
             wrong("22Ω", "That's all in series. R2∥R3 = 3Ω. Total = 6+3 = 9Ω.", "All series"),
             wrong("3Ω", "That's just the parallel combo. Don't forget R1: total = 6+3 = 9Ω.", "Missing R1"),
             wrong("2Ω", "Incorrect. R2∥R3=3Ω, total=6+3=9Ω.", "Wrong calculation")],
            ["1. R2∥R3 = (4×12)/(4+12) = 48/16 = 3Ω",
             "2. R_total = R1 + R2∥R3 = 6+3 = 9Ω"], "level_5_parallel_circuits"),
    ]


def main():
    """Load existing questions, add extras, and save."""
    base_path = Path(__file__).parent / "sample_questions.json"

    with open(base_path, "r") as f:
        data = json.load(f)

    existing = data["questions"]
    max_id = max(q["id"] for q in existing)

    # Collect all extra questions
    extras = []
    extras.extend(extra_topic_1())
    extras.extend(extra_topic_2())
    extras.extend(extra_topic_3())
    extras.extend(extra_topic_4())
    extras.extend(extra_topic_5())
    extras.extend(extra_topic_6())
    extras.extend(extra_topic_7())
    extras.extend(extra_topic_8())
    extras.extend(extra_topic_9())
    extras.extend(extra_mixed_questions())

    # Assign IDs continuing from existing
    for i, q in enumerate(extras, start=max_id + 1):
        q["id"] = i

    all_questions = existing + extras

    # Fix question 87 (4.4) that has a broken answer
    for q in all_questions:
        if q["topic_id"] == "4.4" and "R1=3Ω, R2=6Ω" in q["question_text"]:
            q["question_text"] = "R1=3Ω and R2=6Ω are in series with a 12V battery. What power does R1 dissipate?"
            q["answers"] = [
                {"text": "≈5.33W", "correct": True,
                 "explanation": "R_total=9Ω. I=12/9=4/3A. V_R1=IR1=(4/3)×3=4V. P=V²/R=16/3≈5.33W.",
                 "teaching_point": "Find current first, then voltage across R1, then power"},
                {"text": "48W", "correct": False,
                 "explanation": "Can't use total voltage for one resistor. V_R1=4V, P=16/3≈5.33W.",
                 "common_mistake": "Using total V across one resistor"},
                {"text": "1.33W", "correct": False,
                 "explanation": "That's the current value. P = I²R1 = (4/3)² × 3 ≈ 5.33W.",
                 "common_mistake": "Confusing I with P"},
                {"text": "12W", "correct": False,
                 "explanation": "P_R1 = V_R1²/R1 = 4²/3 = 16/3 ≈ 5.33W.",
                 "common_mistake": "Incorrect calculation"}
            ]
            q["solution_steps"] = [
                "1. R_total = 3+6 = 9Ω",
                "2. I = 12/9 = 4/3 A ≈ 1.33A",
                "3. V_R1 = I × R1 = (4/3) × 3 = 4V",
                "4. P_R1 = V²/R = 16/3 ≈ 5.33W"
            ]

    # Also fix the mixed topic question that has incorrect correct answer text
    for q in all_questions:
        if q["question_text"].startswith("What is the total resistance of 4Ω and 6Ω in series"):
            q["answers"][0] = {
                "text": "≈3.33Ω",
                "correct": True,
                "explanation": "Series: 4+6=10Ω. Then 10Ω ∥ 5Ω = (10×5)/(10+5) = 50/15 ≈ 3.33Ω.",
                "teaching_point": "Solve series first, then parallel"
            }

    data["questions"] = all_questions

    with open(base_path, "w") as f:
        json.dump(data, f, indent=2)

    # Summary
    topic_counts = {}
    for q in all_questions:
        tid = q["topic_id"]
        topic_counts[tid] = topic_counts.get(tid, 0) + 1

    print(f"\nTotal questions: {len(all_questions)}\n")
    print("Questions per topic:")
    for tid in sorted(topic_counts.keys()):
        print(f"  {tid}: {topic_counts[tid]} questions")


if __name__ == "__main__":
    main()
