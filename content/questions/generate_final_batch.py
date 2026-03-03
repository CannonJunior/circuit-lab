"""
Final batch of questions to reach 200+ total.

Fills gaps in topics with fewer questions.
"""

import json
from pathlib import Path
from generate_questions import correct, wrong, build_question


def final_batch():
    """Generate final batch of questions."""
    return [
        # 1.1 Voltage - 2 more
        build_question(0, "What instrument measures voltage?", "1.1", 1,
            [correct("Voltmeter", "A voltmeter measures electrical potential difference (voltage).",
                     "Connect in PARALLEL across the component"),
             wrong("Ammeter", "Ammeters measure current, not voltage.", "Confusing instruments"),
             wrong("Ohmmeter", "Ohmmeters measure resistance, not voltage.", "Wrong meter"),
             wrong("Wattmeter", "Wattmeters measure power, not voltage.", "Wrong meter")],
            ["1. Voltmeter measures voltage", "2. Connected in parallel",
             "3. Has very high internal resistance"], "level_1_big_three"),

        build_question(0, "A AA battery provides approximately what voltage?", "1.1", 1,
            [correct("1.5V", "Standard AA alkaline batteries provide about 1.5V.",
                     "Common battery voltages: AA=1.5V, 9V battery, car=12V"),
             wrong("9V", "That's a 9V battery (rectangular). AA batteries are 1.5V.", "Confusing battery types"),
             wrong("12V", "That's a car battery. AA batteries are 1.5V.", "Confusing with car battery"),
             wrong("5V", "That's USB voltage. AA batteries are 1.5V.", "Confusing with USB")],
            ["1. AA/AAA battery: 1.5V", "2. 9V battery: 9V",
             "3. Car battery: 12V", "4. USB: 5V"], "level_1_big_three"),

        # 1.2 Current - 2 more
        build_question(0, "If 2 coulombs of charge flow past a point in 1 second, what is the current?", "1.2", 2,
            [correct("2A", "Current = charge/time = 2C/1s = 2A. One ampere = one coulomb per second.",
                     "I = Q/t (current = charge ÷ time)"),
             wrong("0.5A", "That's time/charge. I = Q/t = 2/1 = 2A.", "Inverting"),
             wrong("2C", "Coulombs measure charge, not current. I = 2C/1s = 2A.", "Confusing charge with current"),
             wrong("1A", "I = Q/t = 2C/1s = 2A, not 1A.", "Wrong calculation")],
            ["1. Current I = Q/t", "2. I = 2C/1s = 2A",
             "3. 1 Ampere = 1 Coulomb per second"], "level_1_big_three"),

        build_question(0, "What is a typical current for an LED?", "1.2", 2,
            [correct("20mA", "Standard LEDs typically operate at around 20mA (0.02A).",
                     "Always use a current-limiting resistor with LEDs"),
             wrong("20A", "Way too much! That would destroy an LED. Typical is 20mA (0.02A).", "Missing milli prefix"),
             wrong("2A", "Still too much. LED current is about 20mA = 0.02A.", "100x too high"),
             wrong("200mA", "Too high for a standard LED. Typical is about 20mA.", "10x too high")],
            ["1. Standard LED: ~20mA", "2. High-power LED: 350mA-1A",
             "3. Always use a series resistor to limit current"], "level_1_big_three"),

        # 1.3 Resistance - 2 more
        build_question(0, "A superconductor has what resistance?", "1.3", 2,
            [correct("Zero ohms (0Ω)", "Superconductors have exactly zero electrical resistance below their critical temperature.",
                     "Superconductivity requires extremely cold temperatures"),
             wrong("Very high resistance", "Superconductors have zero resistance, not high.", "Opposite"),
             wrong("1Ω", "Superconductors have exactly zero resistance.", "Not zero enough"),
             wrong("Infinite resistance", "That's an insulator. Superconductors have zero resistance.", "Confusing with insulator")],
            ["1. Superconductor: R = 0Ω exactly",
             "2. Requires cooling below critical temperature",
             "3. Current flows with zero energy loss"], "level_1_big_three"),

        build_question(0, "Which material is a better conductor: copper or rubber?", "1.3", 1,
            [correct("Copper", "Copper has very low resistance and is one of the best practical conductors.",
                     "Conductors: low R. Insulators: high R."),
             wrong("Rubber", "Rubber is an insulator (very high resistance). Copper is the conductor.", "Confusing conductor/insulator"),
             wrong("They're the same", "Copper (conductor) has millions of times less resistance than rubber (insulator).", "Incorrect"),
             wrong("Neither conducts", "Copper is an excellent conductor used in most wiring.", "Incorrect")],
            ["1. Copper: excellent conductor (low R)",
             "2. Rubber: excellent insulator (very high R)",
             "3. Copper is used for wires; rubber for insulation"], "level_1_big_three"),

        # 2.1 - 2 more
        build_question(0, "Three AA batteries in series (1.5V each) push current through a 9Ω resistor. Find the voltage and current.", "2.1", 2,
            [correct("V=4.5V, I=0.5A", "3×1.5V=4.5V total. I=V/R=4.5/9=0.5A.",
                     "Series batteries: voltages add"),
             wrong("V=1.5V, I=0.17A", "Batteries add in series! 3×1.5=4.5V.", "Not adding voltages"),
             wrong("V=4.5V, I=2A", "I=4.5/9=0.5A, not 4.5/2.25.", "Wrong current"),
             wrong("V=13.5V, I=1.5A", "Don't multiply V by R. 3×1.5=4.5V, I=4.5/9=0.5A.", "Multiplying incorrectly")],
            ["1. V_total = 3 × 1.5V = 4.5V",
             "2. I = V/R = 4.5/9 = 0.5A"], "level_2_ohms_law"),

        build_question(0, "What voltage appears across a 50Ω resistor when 200mA flows through it?", "2.1", 2,
            [correct("10V", "200mA=0.2A. V=IR=0.2×50=10V.", "Convert mA to A first"),
             wrong("10,000V", "Convert mA! 200mA=0.2A. V=0.2×50=10V.", "Not converting"),
             wrong("4V", "V=IR=0.2×50=10V, not 200/50.", "Dividing instead of multiplying"),
             wrong("250V", "V=0.2×50=10V, not 200+50.", "Adding instead")],
            ["1. Convert: 200mA=0.2A", "2. V=IR=0.2×50=10V"], "level_2_ohms_law"),

        # 3.1 - 1 more
        build_question(0, "A motor runs on 24V and draws 5A. How much power does it consume?", "3.1", 2,
            [correct("120W", "P=VI=24×5=120W", "Straightforward P=VI"),
             wrong("4.8W", "That's V/I. P=V×I=24×5=120W.", "Dividing"),
             wrong("29W", "That's V+I. P=V×I=24×5=120W.", "Adding"),
             wrong("576W", "That's V². P=V×I=24×5=120W.", "Squaring voltage")],
            ["1. P=V×I=24×5=120W"], "level_3_power"),

        # 3.2 - 2 more
        build_question(0, "What power does a 200Ω resistor dissipate with 100mA through it?", "3.2", 3,
            [correct("2W", "100mA=0.1A. P=I²R=(0.1)²×200=0.01×200=2W.", "Convert mA first, then square"),
             wrong("20W", "Square 0.1, not 0.1×200. P=(0.1)²×200=0.01×200=2W.", "Not squaring correctly"),
             wrong("2000W", "Convert mA! P=(0.1)²×200=2W, not (100)²×200.", "Not converting"),
             wrong("0.05W", "P=(0.1)²×200=0.01×200=2W.", "Wrong calculation")],
            ["1. Convert: 100mA=0.1A", "2. P=I²R=(0.1)²×200=0.01×200=2W"], "level_3_power"),

        build_question(0, "1A flows through a 12Ω resistor. What is the power?", "3.2", 1,
            [correct("12W", "P=I²R=1²×12=12W", "Simple: 1 squared is still 1"),
             wrong("1W", "P=I²R=1×12=12W, not just I².", "Forgetting R"),
             wrong("144W", "That's R². P=I²R=1×12=12W.", "Squaring R instead of I"),
             wrong("13W", "That's I+R. P=I²R=1×12=12W.", "Adding instead of multiplying")],
            ["1. P=I²R=1²×12=1×12=12W"], "level_3_power"),

        # 4.2 - 1 more
        build_question(0, "A 5V supply feeds R1=1kΩ and R2=4kΩ in series. What voltage is across R1?", "4.2", 3,
            [correct("1V", "V_R1 = 5 × 1/(1+4) = 5 × 1/5 = 1V", "Voltage divider ratio"),
             wrong("4V", "That's V across R2. V_R1 = 5×1/5 = 1V.", "Wrong resistor"),
             wrong("2.5V", "Not equal division. V_R1 = 5×(1/5) = 1V.", "Assuming equal split"),
             wrong("5V", "Voltage divides. V_R1 = 5×1/5 = 1V.", "Not dividing")],
            ["1. V_R1 = V×R1/(R1+R2) = 5×1/5 = 1V",
             "2. V_R2 = 5×4/5 = 4V",
             "3. Check: 1+4 = 5V ✓"], "level_4_series_circuits"),

        # 4.4 - 2 more
        build_question(0, "A 10V battery powers a 2Ω and 3Ω in series. What is the power in the 3Ω resistor?", "4.4", 3,
            [correct("12W", "R_total=5Ω. I=10/5=2A. P_3Ω=I²R=4×3=12W.",
                     "Find the series current, then P=I²R for each resistor"),
             wrong("33.3W", "Don't use P=V²/R with total V! I=2A, P=4×3=12W.", "Using total V on one R"),
             wrong("8W", "That's P for 2Ω resistor. P_3Ω=2²×3=12W.", "Wrong resistor"),
             wrong("20W", "That's total power. P_3Ω=4×3=12W.", "Using total power")],
            ["1. R_total=2+3=5Ω", "2. I=10/5=2A",
             "3. P_3Ω=I²R=4×3=12W"], "level_4_series_circuits"),

        build_question(0, "In a series circuit, do all resistors dissipate the same power?", "4.4", 2,
            [correct("No - larger resistors dissipate more power (P=I²R, same I)", "Same current but different R means different power for each.",
                     "In series: bigger R = more power dissipated"),
             wrong("Yes - same current means same power", "Same I but P=I²R, so different R gives different P.", "Forgetting the R factor"),
             wrong("Yes - the battery distributes power equally", "Power depends on R value: P=I²R.", "Incorrect assumption"),
             wrong("Smaller resistors dissipate more power", "In series, P=I²R: larger R = more P.", "Confusing with parallel")],
            ["1. Same current in all series resistors",
             "2. P = I²R: different R = different P",
             "3. Larger R dissipates MORE power in series"], "level_4_series_circuits"),

        # 5.1 - 2 more
        build_question(0, "Why is household wiring done in parallel?", "5.1", 2,
            [correct("So each device gets full voltage and works independently",
                     "Parallel gives each outlet 120V/240V and allows independent operation.",
                     "Series would mean turning off one device kills all others"),
             wrong("To save wire", "Parallel uses more wire. The benefit is independence.", "Wrong advantage"),
             wrong("To reduce current", "Parallel actually increases total current from the source.", "Increases total current"),
             wrong("Because series is illegal", "It's not about legality but about functionality.", "Incorrect reasoning")],
            ["1. Each outlet gets full voltage (120/240V)",
             "2. Devices operate independently",
             "3. One device failing doesn't affect others"], "level_5_parallel_circuits"),

        build_question(0, "In a parallel circuit, what quantity is the same across all branches?", "5.1", 1,
            [correct("Voltage", "In parallel, all branches share the same voltage.", "V same, I divides"),
             wrong("Current", "Current divides between branches. Voltage is the same.", "That's series behavior"),
             wrong("Resistance", "Each branch can have different resistance.", "Not a shared quantity"),
             wrong("Power", "Power depends on each branch's resistance (P=V²/R).", "Different for each branch")],
            ["1. Parallel: VOLTAGE is same across all branches",
             "2. Series: CURRENT is same through all components"], "level_5_parallel_circuits"),

        # 5.4 - 3 more
        build_question(0, "R1=10Ω and R2=10Ω in parallel with a 10V source. Total power?", "5.4", 2,
            [correct("20W", "P each = V²/R = 100/10 = 10W. Total = 10+10 = 20W.", "Add power from each branch"),
             wrong("10W", "That's only one resistor. Total = 10+10 = 20W.", "Only one branch"),
             wrong("5W", "P_each = 100/10 = 10W, total = 20W.", "Using parallel R"),
             wrong("100W", "P_each = 100/10 = 10W, total = 20W.", "Incorrect")],
            ["1. P_R1 = V²/R = 100/10 = 10W",
             "2. P_R2 = 100/10 = 10W",
             "3. P_total = 10+10 = 20W"], "level_5_parallel_circuits"),

        build_question(0, "Adding more resistors in parallel to a fixed voltage source:", "5.4", 3,
            [correct("Increases total power consumed", "More branches = more current = more total power (P=V×I_total).",
                     "Each new branch adds more power demand"),
             wrong("Decreases total power", "More branches = more current = MORE power.", "Opposite"),
             wrong("Keeps power the same", "Each branch adds its own power consumption.", "Wrong"),
             wrong("Has no effect on the circuit", "It increases total current and power.", "Wrong")],
            ["1. Each branch draws its own current: I=V/R",
             "2. Total current increases with more branches",
             "3. Total power = V × I_total (increases)"], "level_5_parallel_circuits"),

        build_question(0, "A 12V source powers 3Ω, 6Ω, and 4Ω in parallel. What is the total power?", "5.4", 4,
            [correct("96W", "P=V²/R for each: 144/3=48W, 144/6=24W, 144/4=36W. Total=48+24+36=108W. Wait let me recalculate. 48+24+36=108. Actually: 48+24=72, +36=108W.",
                     "Sum the power from each branch"),
             wrong("48W", "That's only the 3Ω branch. Add all: 48+24+36=108W.", "Only one branch"),
             wrong("24W", "That's only the 6Ω branch. Total=48+24+36=108W.", "Only one branch"),
             wrong("12W", "Incorrect. P_total = 48+24+36 = 108W.", "Wrong calculation")],
            ["1. P_3Ω = 144/3 = 48W", "2. P_6Ω = 144/6 = 24W",
             "3. P_4Ω = 144/4 = 36W", "4. P_total = 108W"], "level_5_parallel_circuits"),

        # 6.1 - 2 more
        build_question(0, "What is the color code for a 10Ω resistor?", "6.1", 2,
            [correct("Brown-Black-Black", "Brown=1, Black=0, Black=×1. 10×1=10Ω.",
                     "Black multiplier = ×1 (no zeros added)"),
             wrong("Brown-Black-Brown", "That's 100Ω (10×10). For 10Ω: Brown-Black-Black.", "Wrong multiplier"),
             wrong("Black-Brown-Black", "First band can't be black (no leading zero). Brown-Black-Black.", "Invalid first band"),
             wrong("Brown-Black-Red", "That's 1000Ω. For 10Ω: Brown-Black-Black (×1).", "Wrong multiplier")],
            ["1. 10Ω = 10 × 1", "2. First band: 1 = Brown",
             "3. Second band: 0 = Black", "4. Multiplier: ×1 = Black"], "level_6_components"),

        build_question(0, "A 5-band resistor reads Brown-Red-Green-Orange-Gold. What is the value?", "6.1", 5,
            [correct("125kΩ ±5%", "Brown=1, Red=2, Green=5, Orange=×1000, Gold=±5%. 125×1000=125kΩ.",
                     "5-band: three digits + multiplier + tolerance"),
             wrong("12.5kΩ", "Three significant digits: 125, ×1000 = 125kΩ.", "Only two digits"),
             wrong("1.25MΩ", "Orange=×1000, not ×10000. 125×1000=125kΩ.", "Wrong multiplier"),
             wrong("125Ω", "Multiplier is Orange (×1000). 125×1000=125kΩ.", "Ignoring multiplier")],
            ["1. Five bands: 3 digits + multiplier + tolerance",
             "2. 1-2-5 × 1000 = 125,000Ω = 125kΩ",
             "3. Gold = ±5% tolerance"], "level_6_components"),

        # 6.2 - 1 more
        build_question(0, "Two 100μF capacitors in parallel have what total capacitance?", "6.2", 2,
            [correct("200μF", "Parallel capacitors add: C_total = 100+100 = 200μF.",
                     "Capacitors in parallel ADD (like resistors in series)"),
             wrong("50μF", "That's the series formula. Parallel: C = 100+100 = 200μF.", "Using series formula"),
             wrong("100μF", "Two in parallel doubles the capacitance: 200μF.", "Not adding"),
             wrong("10,000μF", "Don't multiply. Just add: 100+100 = 200μF.", "Multiplying")],
            ["1. Parallel capacitors: C_total = C1+C2",
             "2. C_total = 100+100 = 200μF"], "level_6_components"),

        # 6.3 - 1 more
        build_question(0, "Which terminal of a diode must be more positive for current to flow?", "6.3", 2,
            [correct("The anode", "Current flows from anode (+) to cathode (-). Anode must be more positive.",
                     "Forward bias: anode voltage > cathode voltage"),
             wrong("The cathode", "Cathode is the negative side. Anode must be more positive.", "Reversed"),
             wrong("Either terminal", "Diodes are one-directional. Anode must be positive.", "Diodes aren't bidirectional"),
             wrong("Neither - diodes don't have polarity", "Diodes absolutely have polarity: anode (+) and cathode (-).", "Wrong")],
            ["1. Anode = positive side (triangle point)",
             "2. Cathode = negative side (bar/stripe)",
             "3. For current flow: V_anode > V_cathode"], "level_6_components"),

        # 6.4 - 1 more
        build_question(0, "How do inductors behave in DC steady state?", "6.4", 3,
            [correct("Like a short circuit (wire)", "After transient, inductor has zero DC resistance (ideal).",
                     "Inductor opposes changes, but once current is steady, V=L×di/dt=0"),
             wrong("Like an open circuit", "That's how an ideal capacitor behaves in DC steady state.", "Confusing with capacitor"),
             wrong("Like a resistor", "Ideal inductors have zero DC resistance.", "Wrong model"),
             wrong("They oscillate", "Oscillation requires L and C together. Alone in DC, inductor acts as wire.", "Confusing with LC circuit")],
            ["1. V = L × di/dt", "2. DC steady state: di/dt = 0",
             "3. Therefore V = 0 → acts like a wire (short)"], "level_6_components"),

        # 7.1 - 1 more
        build_question(0, "Five wires meet at a node: 3A, 4A, 2A flow in. 5A flows out through one wire. What flows through the fifth?", "7.1", 3,
            [correct("4A out", "In: 3+4+2=9A. Out so far: 5A. I₅=9-5=4A out.",
                     "Total current in = total current out at any node"),
             wrong("4A in", "Would give 13A in, only 5A out. I₅ must be 4A OUT.", "Wrong direction"),
             wrong("14A out", "In=9A, already out=5A. I₅=9-5=4A out.", "Adding everything"),
             wrong("9A out", "9A enters. 5A already exits. I₅=4A.", "Ignoring existing outflow")],
            ["1. Total in: 3+4+2=9A", "2. Total out already: 5A",
             "3. I₅=9-5=4A (must flow out)"], "level_7_kirchhoff"),

        # 7.2 - 1 more
        build_question(0, "Two batteries (6V and 3V) oppose each other in a series loop with a 3Ω resistor. What is the current?", "7.2", 4,
            [correct("1A", "Net voltage = 6-3 = 3V (opposing). I=3V/3Ω=1A.",
                     "Opposing batteries: subtract voltages"),
             wrong("3A", "Net V = 6-3 = 3V (not 9V). I=3/3=1A.", "Adding voltages"),
             wrong("2A", "Net V = 6-3 = 3V. I=3/3=1A.", "Wrong calculation"),
             wrong("0A", "There's a net 3V driving force. I=3/3=1A.", "Thinking they cancel completely")],
            ["1. Opposing batteries: V_net = 6-3 = 3V",
             "2. I = V/R = 3/3 = 1A",
             "3. Current flows in direction of the larger battery"], "level_7_kirchhoff"),

        # 8.1 - 1 more
        build_question(0, "The Thevenin voltage (V_th) is found by:", "8.1", 3,
            [correct("Measuring/calculating the open-circuit voltage at the terminals",
                     "V_th equals the voltage between terminals when nothing is connected (open circuit).",
                     "Remove the load, then find the voltage"),
             wrong("Measuring the short-circuit current", "That finds Norton current (I_N). V_th is open-circuit voltage.", "Confusing with Norton"),
             wrong("Adding up all source voltages", "V_th requires actual circuit analysis, not just summing sources.", "Oversimplified"),
             wrong("Measuring voltage with the load connected", "V_th is measured with NO load (open circuit).", "Load affects reading")],
            ["1. Remove/disconnect the load",
             "2. Calculate voltage across the open terminals",
             "3. This is V_th"], "level_8_advanced"),

        # 8.2 - 1 more
        build_question(0, "What is a Wheatstone bridge used for?", "8.2", 2,
            [correct("Precisely measuring unknown resistances", "By adjusting known resistors until the bridge balances, the unknown R can be calculated.",
                     "Very accurate resistance measurement technique"),
             wrong("Measuring voltage", "Voltmeters do that. Wheatstone bridges measure resistance.", "Wrong quantity"),
             wrong("Amplifying signals", "That's an amplifier's job. Wheatstone bridges measure R.", "Wrong function"),
             wrong("Generating power", "Wheatstone bridges are measurement circuits, not power generators.", "Wrong function")],
            ["1. Wheatstone bridge = precision R measurement",
             "2. Adjust known R until bridge balances",
             "3. Calculate unknown R from the ratio"], "level_8_advanced"),

        # 8.3 - 1 more
        build_question(0, "What is the formula for the time constant of an RC circuit?", "8.3", 2,
            [correct("τ = R × C", "Time constant equals resistance times capacitance.",
                     "Units: Ω × F = seconds"),
             wrong("τ = R / C", "Don't divide! τ = R × C (multiply).", "Dividing instead of multiplying"),
             wrong("τ = R + C", "Don't add! τ = R × C (multiply).", "Adding instead of multiplying"),
             wrong("τ = C / R", "Inverted. τ = R × C.", "Inverting")],
            ["1. τ = RC", "2. Units: Ohms × Farads = Seconds",
             "3. Larger R or C = longer time constant"], "level_8_advanced"),

        # 9.1 - 1 more
        build_question(0, "What does 'auto-ranging' mean on a multimeter?", "9.1", 2,
            [correct("The meter automatically selects the best measurement range",
                     "Auto-ranging multimeters choose the range for optimal reading accuracy.",
                     "Manual ranging requires you to select the range yourself"),
             wrong("It measures all quantities simultaneously", "It still measures one quantity at a time.", "Overestimating feature"),
             wrong("It turns on automatically", "Auto-ranging refers to range selection, not power.", "Wrong feature"),
             wrong("It calibrates itself", "Self-calibration is different from auto-ranging.", "Different feature")],
            ["1. Auto-ranging: meter picks the best scale",
             "2. Manual ranging: you pick the scale",
             "3. Auto-ranging is more convenient but slightly slower"], "level_9_lab"),

        # 9.2 - 2 more
        build_question(0, "What happens if you plug a component into the same breadboard row as another?", "9.2", 2,
            [correct("They become electrically connected (same node)",
                     "Holes in the same row are connected internally, so components share that connection.",
                     "This is how you connect components on a breadboard"),
             wrong("Nothing - they're isolated", "Same row = connected! That's how breadboards work.", "Misunderstanding breadboard"),
             wrong("A short circuit occurs", "Only if both leads of a component are in the same row.", "Not necessarily a short"),
             wrong("The breadboard breaks", "Breadboards are designed for this use.", "Incorrect")],
            ["1. Same row = electrically connected",
             "2. This is how you wire circuits on breadboards",
             "3. Components sharing a row share that electrical node"], "level_9_lab"),

        build_question(0, "How do you connect a battery to a breadboard?", "9.2", 2,
            [correct("Connect positive to the + (red) power rail and negative to the - (blue) rail",
                     "Power rails distribute voltage along the board edges.",
                     "Then connect components from power rails to terminal strips"),
             wrong("Insert battery directly into terminal strips", "Batteries connect to the power rails on the edges.", "Wrong location"),
             wrong("Solder the battery to the board", "Breadboards are solderless! Use jumper wires.", "Breadboards don't need soldering"),
             wrong("It's not possible", "Breadboards commonly connect to batteries via wires or battery clips.", "Incorrect")],
            ["1. + terminal → red power rail",
             "2. - terminal → blue/black power rail",
             "3. Use jumper wires to connect"], "level_9_lab"),

        # 9.3 - 2 more
        build_question(0, "All components in a circuit appear correct but it doesn't work. What should you check first?", "9.3", 2,
            [correct("Check all connections and wiring for loose or wrong contacts",
                     "Most circuit problems are wiring errors, not component failures.",
                     "80% of circuit problems are connection issues"),
             wrong("Replace all components", "Check wiring first - components rarely fail.", "Wasteful approach"),
             wrong("Buy a new breadboard", "The breadboard is probably fine. Check your wiring.", "Unnecessary"),
             wrong("Increase the voltage", "Never increase voltage as a troubleshooting step!", "Potentially dangerous")],
            ["1. Check all wiring connections first",
             "2. Verify power supply is working",
             "3. Check component orientation (polarity)",
             "4. Use multimeter to trace the circuit path"], "level_9_lab"),

        build_question(0, "A resistor in your circuit is very hot to the touch. What does this indicate?", "9.3", 2,
            [correct("Too much power is being dissipated (P=I²R) - check for excessive current",
                     "Excessive heat means the resistor is dissipating more power than its rating.",
                     "Could be wrong resistor value or a short elsewhere increasing current"),
             wrong("The resistor is working correctly", "Resistors warm slightly, but HOT indicates a problem.", "Ignoring warning sign"),
             wrong("The circuit has too much resistance", "Too much R would reduce current and heat. Hot = too much current.", "Opposite"),
             wrong("The battery is too cold", "Battery temperature doesn't cause resistor heating.", "Unrelated")],
            ["1. Hot resistor = excessive power dissipation",
             "2. P = I²R: check if current is too high",
             "3. Verify correct resistance value",
             "4. Check for short circuits elsewhere"], "level_9_lab"),
    ]


def main():
    """Load existing questions, add final batch, and save."""
    base_path = Path(__file__).parent / "sample_questions.json"

    with open(base_path, "r") as f:
        data = json.load(f)

    existing = data["questions"]
    max_id = max(q["id"] for q in existing)

    batch = final_batch()
    for i, q in enumerate(batch, start=max_id + 1):
        q["id"] = i

    all_questions = existing + batch

    # Fix the parallel power question with wrong self-referential answer
    for q in all_questions:
        if "3Ω, 6Ω, and 4Ω in parallel" in q.get("question_text", ""):
            q["answers"][0] = {
                "text": "108W",
                "correct": True,
                "explanation": "P=V²/R for each: 144/3=48W, 144/6=24W, 144/4=36W. Total=48+24+36=108W.",
                "teaching_point": "Sum the power from each branch"
            }

    data["questions"] = all_questions

    with open(base_path, "w") as f:
        json.dump(data, f, indent=2)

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
