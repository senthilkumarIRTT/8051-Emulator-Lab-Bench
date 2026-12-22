# 8051 Lab Bench

A browser-based **8051 microcontroller emulator** for laboratory practice. Write assembly, assemble it, then step or run it while watching the registers, flags, memory, ports, timers and serial port. Connect simulated lab modules (DC motor, stepper motor, ADC, DAC and keypad) and see how the program drives real-world hardware.

It runs entirely in the browser from a single `index.html`. There is nothing to install, no server and no account.

![8051 Lab Bench main window](docs/screenshot-main.png)

> **Developed by Dr. R. Senthilkumar, Assistant Professor, Department of ECE, Government College of Engineering Erode.**

---

## Contents

1. [Features](#features)
2. [Quick start](#quick-start)
3. [Using the software](#using-the-software)
4. [Writing programs: assembler reference](#writing-programs-assembler-reference)
5. [Lab modules](#lab-modules)
6. [Exercise list](#exercise-list)
7. [Keyboard shortcuts](#keyboard-shortcuts)
8. [What is and is not simulated](#what-is-and-is-not-simulated)
9. [Project structure](#project-structure)
10. [Development](#development)
11. [Publishing on GitHub Pages](#publishing-on-github-pages)
12. [Troubleshooting](#troubleshooting)
13. [Licence](#licence)
14. [Credits](#credits)

---

## Features

- **Full 8051 instruction set** (all 111 instructions, 113 operand forms) with a two-pass assembler.
- **Clear error messages** with line numbers. Click an error to jump to that line.
- **Step, Step over, Run and Reset**, with breakpoints and five speed settings, from 2 instructions per second to 20 times real time.
- **Live CPU view**: A, B, DPTR, SP, PC, PSW, R0 to R7 of the active bank, flags, cycle count, instruction count and elapsed time for the chosen crystal. Changed values are highlighted.
- **Memory views**: internal RAM (including the upper 128 bytes), all SFRs, external RAM and code memory. Internal and external RAM can be edited.
- **Ports P0 to P3** with LEDs, input switches, a seven-segment display (common cathode or anode) and a serial terminal with keyboard input.
- **Timers 0 and 1** (modes 0 to 3, counter mode, GATE), **five interrupt sources with two priority levels**, and the serial port.
- **Five lab modules** with wiring tables and live visuals: DC motor (with PWM), stepper motor, ADC0804, DAC0808 (with an oscilloscope trace and frequency readout), and a 4 x 4 keypad.
- **31 ready-made exercises**, each with an aim, an expected result, and starter code. Exercises with a fixed answer check themselves when the program halts.
- Works on phones and tablets. Light and dark themes follow the device.
- Reusable offline: copy `index.html` to a USB stick or a lab server and open it.

### Screenshots

| Stepper motor | DAC with oscilloscope |
|---|---|
| ![Stepper motor module](docs/screenshot-stepper.png) | ![DAC module with scope trace](docs/screenshot-dac.png) |

| DC motor with PWM | ADC0804 |
|---|---|
| ![DC motor module](docs/screenshot-dc-motor.png) | ![ADC module](docs/screenshot-adc.png) |

| Keypad |
|---|
| ![Keypad module](docs/screenshot-keypad.png) |

---

## Quick start

**Option 1: open the file.** Download or clone this repository and double-click `index.html`. It opens in any current browser (Chrome, Edge, Firefox, Safari).

**Option 2: GitHub Pages.** Publish the repository (see [Publishing on GitHub Pages](#publishing-on-github-pages)) and share the link with students.

**Option 3: local server** (only if your browser blocks local files):

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

The page loads two fonts from Google Fonts when it is online. If it is offline, it uses the system fonts instead and everything else works the same.

---

## Using the software

### 1. Pick an exercise or start blank

Use the **Exercise** drop-down at the top. Each exercise shows its **Aim** and **Expected** result above the editor. The starter code is loaded and assembled for you. Choose **Blank program** to write your own.

Your edits to each exercise are kept while the page stays open. **Restore starter code** puts the original back. The page does not save files, so **copy your program out of the editor before closing the tab**.

### 2. Assemble

Press **Assemble** (or `Ctrl+Enter`). If the program is correct, the Messages panel shows the size and address range. If not, each error is listed with its line number. Click an error to jump to that line in the editor.

Step, Step over and Run assemble the program automatically when the source has changed.

### 3. Step through the program

- **Step** (`F8`) runs one instruction. The current line is marked with a triangle in the editor gutter.
- **Step over** runs a whole `ACALL` or `LCALL` as one step.
- Registers, flags, ports and memory update after every step. A value that changed is highlighted.
- The **Listing** tab shows the address and machine code of every line.

### 4. Run the program

- **Run** (`F9`) runs at the speed chosen in the **Speed** menu. Press it again to pause.
- **Real time** runs at the speed of the chosen crystal, so a 12 MHz chip executes about one million machine cycles per second. **Turbo** is 20 times faster, which is useful for the long delays in the motor exercises.
- **Reset** returns the CPU to its power-on state: RAM cleared, PC = 0000H, ports = FFH.
- A program ends when it reaches `SJMP $` with interrupts disabled. The status shows **Halted** together with the instruction and cycle counts.

### 5. Breakpoints

Open the **Listing** tab and click in the left margin next to an instruction. A red dot appears. Run stops before that instruction executes. Click the dot again to remove it.

### 6. Watch the hardware

| Panel | What it shows |
|---|---|
| **CPU** | Registers, flags, `IE` and `TCON`, cycle and instruction counts, and elapsed time at the chosen crystal frequency |
| **Lab module** | The connected device. Choose it in the **Connected** menu. Wiring is shown in a table |
| **Ports, display and serial** | P0 to P3 pin levels (LEDs) and input switches, a seven-segment display, a serial terminal |
| **Memory** | Internal RAM, SFRs, external RAM and code, with a write box for RAM |

**Ports.** Each LED shows the level on the pin, which is the port latch ANDed with the external level. Each switch drives the pin from outside: up is 1, down is 0. To read a pin as an input, the program must first write 1 to its latch, as on the real chip. P3.2 and P3.3 raise INT0 and INT1 on a falling edge, and P3.4 and P3.5 are the counter inputs T0 and T1.

**Seven-segment display.** Choose which port drives it and whether it is common cathode or common anode. Bit 0 is segment a, bit 6 is segment g, and bit 7 is the decimal point.

**Serial terminal.** Characters written to `SBUF` appear in the terminal. Type text into the box and press **Send** to feed the serial receiver. The program must set `REN` (SCON bit 4) to receive.

**Memory editing.** Click a cell in Internal RAM or External RAM to fill its address into the write box, type a value in hex and press **Write**. Use the arrows to page through external RAM and code.

### 7. Change the crystal

The **Crystal** menu sets the frequency (6, 11.0592, 12 or 24 MHz). It changes the elapsed time shown, the speed of Real time mode, and the ADC conversion time. One machine cycle is 12 oscillator periods.

---

## Writing programs: assembler reference

### Source format

```asm
label:  MNEMONIC  operand1, operand2   ; comment
```

- Labels end with a colon. A label can stand on its own line.
- Mnemonics, registers and names are not case sensitive. Labels are not case sensitive either, so `Loop` and `LOOP` are the same label.
- Comments start with `;`.

### Number formats

| Format | Example |
|---|---|
| Hexadecimal, `H` suffix | `0F5H`, `25H` (a number that starts with a letter needs a leading `0`) |
| Hexadecimal, `0x` prefix | `0x25` |
| Decimal | `37` |
| Binary, `B` suffix | `00100101B` |
| Character | `'A'` |
| Current address | `$` |

Expressions can use `+ - * / %`, `& | ^ ~`, `<<` `>>`, brackets, and `HIGH(x)` and `LOW(x)`.

### Directives

| Directive | Meaning |
|---|---|
| `ORG addr` | Set the address of the next byte |
| `END` | Stop assembling |
| `name EQU value` | Define a constant |
| `name BIT P1.0` | Name a bit address |
| `name DATA 30H` | Name a direct address |
| `DB 1, 2, 'text', 0` | Define bytes and text |
| `DW 1234H` | Define 16-bit words, high byte first |
| `DS n` | Reserve `n` bytes |

### Bit addresses

`P1.0`, `ACC.7`, `PSW.3`, `20H.3` (bit-addressable RAM is 20H to 2FH), or any of the predefined names: `CY AC F0 RS1 RS0 OV`, `TF0 TR0 TF1 TR1 IE0 IT0 IE1 IT1`, `EA ES ET1 EX1 ET0 EX0`, `SM0 SM1 SM2 REN TB8 RB8 TI RI`.

### Predefined names

`P0 P1 P2 P3 SP DPL DPH PCON TCON TMOD TL0 TL1 TH0 TH1 SCON SBUF IE IP PSW ACC B`

### Instruction set

| Group | Instructions |
|---|---|
| Data transfer | `MOV`, `MOVC A,@A+DPTR`, `MOVC A,@A+PC`, `MOVX`, `PUSH`, `POP`, `XCH`, `XCHD` |
| Arithmetic | `ADD`, `ADDC`, `SUBB`, `INC`, `DEC`, `MUL AB`, `DIV AB`, `DA A` |
| Logic | `ANL`, `ORL`, `XRL`, `CLR A`, `CPL A`, `SWAP A`, `RL`, `RLC`, `RR`, `RRC` |
| Bit | `CLR`, `SETB`, `CPL`, `ANL C`, `ORL C`, `MOV C`, `MOV bit,C` |
| Jump and call | `SJMP`, `AJMP`, `LJMP`, `JMP @A+DPTR`, `ACALL`, `LCALL`, `RET`, `RETI`, `CALL` and `JMP` (the assembler picks the form) |
| Conditional | `JZ`, `JNZ`, `JC`, `JNC`, `JB`, `JNB`, `JBC`, `CJNE`, `DJNZ` |
| Other | `NOP` |

### Typical assembler messages

| Message | Cause |
|---|---|
| `Unknown instruction "..."` | A mistyped mnemonic |
| `Operands do not fit ...` | The operand combination does not exist on the 8051 |
| `MOV Rn,Rn does not exist` | Register to register moves must go through A |
| `Jump target is N bytes away` | `SJMP`, `JZ`, `DJNZ` and similar reach only -128 to +127 bytes. Use `LJMP` or a nearer label |
| `Target is outside the current 2K page` | `AJMP` or `ACALL` cannot reach it. Use `LJMP` or `LCALL` |
| `Undefined symbol "..."` | A label or name that was never defined |
| `... does not fit in 8 bits` | An immediate value above 255 |
| `... is not bit-addressable` | The bit syntax was used on a byte that has no bit addresses |

### A first program

```asm
; Add 5 and 7 and store the sum in 30H
        MOV A, #5
        ADD A, #7
        MOV 30H, A
        SJMP $            ; stop here
```

Assemble it, press Step four times and watch `A` change to `0CH` and `30H` become `0CH` in the Internal RAM view.

---

## Lab modules

Choose a module in the **Connected** menu of the **Lab module** panel. Selecting an exercise connects the module it needs. Changing the module resets the CPU. Port 0 is never used by a module, so it stays free for LEDs or the seven-segment display. Switches on a port that a module uses are disabled so they do not fight the device.

### DC motor (L293D H-bridge)

| Signal | Pin |
|---|---|
| IN1 | P1.0 |
| IN2 | P1.1 |
| EN (PWM input) | P1.2 |

IN1 = 1 and IN2 = 0 runs the motor clockwise. IN1 = 0 and IN2 = 1 runs it anticlockwise. Equal inputs with EN high brake it. EN low lets it coast. Full speed is 3000 rpm. The motor has inertia and the panel shows its mode, average drive duty, speed in rpm, and a speed history. Switching EN quickly acts as **PWM**: the average duty sets the speed.

### Stepper motor (ULN2003 driver)

| Signal | Pin |
|---|---|
| Coil A | P1.0 |
| Coil B | P1.1 |
| Coil C | P1.2 |
| Coil D | P1.3 |

The motor turns **7.5 degrees per full step, 48 full steps per turn**, and 3.75 degrees per half step. The panel draws the four coils and the rotor, and shows angle, full steps, turns, direction, speed and missed steps.

| Drive | Coil patterns (clockwise) |
|---|---|
| Wave (one coil) | `01H, 02H, 04H, 08H` |
| Full step (two coils) | `03H, 06H, 0CH, 09H` |
| Half step | `01H, 03H, 02H, 06H, 04H, 0CH, 08H, 09H` |

Rotating the byte `66H` with `RL A` gives the full-step clockwise sequence. `RR A` reverses it. The first energised pattern locks the rotor into its start position. The panel warns you when:

- the sequence skips a phase, so the rotor only vibrates,
- opposite or three coils are on together,
- steps are closer than 1 ms apart, so the rotor cannot follow.

### ADC (ADC0804)

| Signal | Pin | Meaning |
|---|---|---|
| DB0 to DB7 | P1 | Data outputs, read by the 8051 |
| /WR | P2.0 | Start of conversion, low then high |
| /RD | P2.1 | Output enable, active low |
| INTR | P2.2 | Goes low when the conversion is finished |
| /CS | P2.3 | Chip select, active low |

Move the **Analog input** slider (0 to 5 V) or use the preset buttons. The code is `Vin x 256 / 5`, rounded down, so 2.50 V gives `80H`. A conversion starts on the rising edge of /WR while /CS is low and takes 100 microseconds. The standard read sequence is:

```asm
        CLR CS
        CLR ADCWR
        SETB ADCWR        ; start
WAIT:   JB INTR, WAIT     ; wait for end of conversion
        CLR ADCRD
        MOV A, P1         ; read the result
        SETB ADCRD
        SETB CS
```

### DAC (DAC0808)

| Signal | Pin |
|---|---|
| D0 to D7 | P1.0 to P1.7 |

The output is `5 V x code / 256`. The panel draws an **oscilloscope trace** of everything the program writes to P1, with the code, voltage, peak-to-peak value and frequency. The time window is set automatically to show about three periods. Choose a fixed window from the menu to look closer.

### Keypad (4 x 4)

| Signal | Pin | Direction |
|---|---|---|
| Rows R0 to R3 | P1.0 to P1.3 | Outputs, driven low one at a time |
| Columns C0 to C3 | P1.4 to P1.7 | Inputs with pull-ups. Set their latches to 1 |

The keys are labelled `1 2 3 A / 4 5 6 B / 7 8 9 C / * 0 # D`. **Key number = row x 4 + column**, so key `1` is 0 and key `D` is 15. A pressed key joins its row to its column, so the column reads 0 when its row is driven low.

By default a clicked key **stays down until it is clicked again**, because the emulator is slower than a human finger. Untick the box for a momentary press. The computer keyboard also works (0 to 9, A to D, `*` and `#`) when no text box has focus.

---

## Exercise list

All exercises are in the **Exercise** menu, in the order below. The classic exercises check their own results when the program halts.

| # | Group | Exercise | Module | What it shows |
|---|---|---|---|---|
| 1 | Arithmetic | Add two 8-bit numbers | None | Add F5H and 1CH |
| 2 | Arithmetic | 16-bit addition | None | Add 12F8H and 0A47H using ADD for the low bytes and ADDC for the high bytes |
| 3 | Arithmetic | Packed BCD addition with DA | None | Add 47 and 38 as packed BCD, then add 99 and 01 and capture the carry into the hundreds digit |
| 4 | Arithmetic | Multiply and divide | None | Multiply 200 by 15 and divide 250 by 7 with MUL AB and DIV AB |
| 5 | Arithmetic | Hex to decimal digits | None | Split the byte DBH (219) into hundreds, tens and ones using DIV AB twice |
| 6 | Arithmetic | Factorial of 5 | None | Compute 5! with a DJNZ loop around MUL AB |
| 7 | Data and arrays | Block transfer | None | Fill 30H-37H with 11H, 22H . |
| 8 | Data and arrays | Largest number in an array | None | Read six bytes from a table in code memory with MOVC and keep the largest in 30H |
| 9 | Data and arrays | Bubble sort, ascending | None | Sort six unsigned bytes stored at 40H-45H using nested loops and a compare-and-swap step |
| 10 | Data and arrays | Count the 1 bits in a byte | None | Rotate B7H through the carry flag eight times and count how many times CY is set |
| 11 | Ports and I/O | Switches to LEDs | None | Read the switches on P2 and show them on the LEDs of P1 |
| 12 | Ports and I/O | LED blinker | None | Blink all LEDs on P1 using a software delay subroutine |
| 13 | Ports and I/O | Running LED | None | Move a single lit bit across P1 with RL A, one step per delay |
| 14 | Ports and I/O | Seven-segment counter | None | Count 0 to 9 on the seven-segment display wired to P0, using a lookup table in code memory |
| 15 | Timers and serial | Timer 0 delay by polling | None | Use Timer 0 in mode 1 to wait 50 ms (12 MHz crystal) and toggle P1.0 each time TF0 sets |
| 16 | Timers and serial | Timer 0 interrupt | None | Generate a 1 ms tick with the Timer 0 interrupt |
| 17 | Timers and serial | Serial transmit | None | Send a text string out of the serial port at 9600 baud (11.0592 MHz crystal, Timer 1 mode 2 baud generator) |
| 18 | DC motor | DC motor direction control | DC motor | Drive a DC motor through an L293D H-bridge |
| 19 | DC motor | DC motor speed control with PWM | DC motor | Vary the motor speed by switching EN on and off about 480 times a second |
| 20 | Stepper motor | Stepper motor, continuous rotation | Stepper motor | Rotate a 7.5 degree stepper clockwise with the two-coil full-step sequence 66H, CCH, 99H, 33H |
| 21 | Stepper motor | Stepper motor, one turn then back half a turn | Stepper motor | Count steps to turn the shaft a known angle |
| 22 | Stepper motor | Stepper motor, half-step drive from a table | Stepper motor | Half stepping alternates one coil and two coils, so the rotor moves 3.75 degrees per step |
| 23 | ADC (0804) | ADC0804 read and display | ADC | Start a conversion, wait for INTR, read the 8-bit result and show it on the P0 LEDs |
| 24 | ADC (0804) | ADC0804 bar-graph level meter | ADC | Turn the conversion result into a bar of 1 to 8 lit LEDs on P0 |
| 25 | DAC (0808) | DAC0808 sawtooth wave | DAC | Count the DAC input from 00H to FFH and let it wrap round |
| 26 | DAC (0808) | DAC0808 square wave | DAC | Alternate between 00H and FFH with a delay between each, so the output switches between 0 V and full scale |
| 27 | DAC (0808) | DAC0808 triangle wave | DAC | Count up from 00H to FFH, then count down back to 00H |
| 28 | DAC (0808) | DAC0808 sine wave from a table | DAC | Output a 32-point sine wave |
| 29 | Keypad (4 x 4) | Keypad scan, key number on LEDs | Keypad | Scan a 4 x 4 keypad |
| 30 | Keypad (4 x 4) | Keypad to seven-segment display | Keypad | Show the number of the pressed key as a hex digit 0 to F on the seven-segment display wired to P0 |
| 31 | Keypad (4 x 4) | Keypad to serial terminal | Keypad | Send the character printed on each key to the serial port |

---

## Keyboard shortcuts

| Key | Action |
|---|---|
| `Ctrl+Enter` (or `Cmd+Enter`) | Assemble |
| `F8` | Step |
| `F9` | Run or pause |
| `Tab` (in the editor) | Insert spaces |
| `0` to `9`, `A` to `D`, `*`, `#` | Press keypad keys when the keypad module is connected |

---

## What is and is not simulated

The emulator is built for teaching, so it favours clear behaviour over exact electrical detail. Please check timing-critical lab work on real hardware.

**Simulated**

- All instructions, with machine-cycle counts per the standard 12-clock 8051.
- Flags `CY`, `AC`, `OV` and `P`, register banks, stack, direct, indirect and bit addressing, 64 KB code memory and 64 KB external data memory.
- The upper 128 bytes of internal RAM (reached only by indirect addressing, as on the 8052). SFR addresses are reached by direct addressing.
- Timers 0 and 1: modes 0, 1, 2 and 3, counter mode on T0 and T1, GATE with INT0 and INT1.
- Interrupts: INT0, Timer 0, INT1, Timer 1 and the serial port, with the 8051 priority rules and `RETI`.
- Port reads from pins, and read-modify-write instructions from the latch.

**Simplified**

- The serial port is a text channel. A transmitted byte takes a fixed short time, independent of baud rate and SCON mode. The baud rate registers are accepted but not used for timing.
- Timer 2, `PCON` power modes and watchdogs are not present.
- The ADC conversion time is fixed at 100 microseconds. Motors are first-order models: their speed follows the drive with a lag, not a full electrical model.
- Real time mode follows the crystal frequency, but the browser decides how smooth it looks.

---

## Project structure

```
8051-lab-bench/
├── index.html           Single-file build. Open this in a browser
├── README.md            This file
├── LICENSE              MIT licence
├── package.json         npm scripts for tests and build
├── build.py             Joins src/ into index.html
├── src/
│   ├── cpu.js           8051 CPU core: instructions, timers, serial, interrupts
│   ├── asm.js           Two-pass assembler
│   ├── examples.js      Classic exercises (arithmetic, arrays, ports, timers, serial)
│   ├── examples2.js     Interfacing exercises (motors, ADC, DAC, keypad)
│   ├── mods.js          Simulators for the five lab modules
│   ├── modui.js         Lab module panel: wiring tables and visuals
│   ├── app.js           Editor, controls, registers, ports, memory views
│   ├── head.html        Page title, theme and styles
│   └── body.html        Page layout
├── tests/
│   ├── helpers.js       Loads the sources for Node.js
│   ├── core.test.js     Runs the classic exercises and checks results
│   └── modules.test.js  Runs the interfacing exercises against the module simulators
└── docs/                Screenshots used in this README
```

---

## Development

You need [Node.js](https://nodejs.org) 16 or newer for the tests and Python 3 for the build. The application itself has no dependencies.

```bash
npm test          # runs both test files
npm run build     # rebuilds index.html from src/
```

Without npm:

```bash
node tests/core.test.js
node tests/modules.test.js
python3 build.py
```

**Adding an exercise.** Add an object to `EXAMPLES` in `src/examples.js` or `src/examples2.js`:

```js
{ id: 'my_ex', group: 'My group', name: 'My exercise',
  aim: 'What the student should do.',
  expect: 'What they should see.',
  chk: [['30H', 0x30, 0x0C]],      // optional: label, address, expected value
  mod: 'dc',                       // optional: none | dc | step | adc | dac | key
  code: `        MOV A, #5
        ADD A, #7
        MOV 30H, A
        SJMP $
` }
```

Then run `python3 build.py` to refresh `index.html`.

**Adding a module.** Write a simulator class with `reset()`, `onPort(port, old, new)` and `pin(port)` in `src/mods.js`, register it in `MODULES`, and add its panel to `src/modui.js`.

---

## Publishing on GitHub Pages

1. Create a new repository on GitHub and upload all files, or from a terminal:

   ```bash
   git init
   git add .
   git commit -m "8051 Lab Bench"
   git branch -M main
   git remote add origin https://github.com/<your-user>/8051-lab-bench.git
   git push -u origin main
   ```

2. In the repository, open **Settings > Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, select `main` and `/ (root)`, then **Save**.
4. After a minute the emulator is live at `https://<your-user>.github.io/8051-lab-bench/`.

---

## Troubleshooting

| Problem | What to do |
|---|---|
| The program does nothing after Run | Check the status chip. If it says *Edited, not assembled*, press Assemble |
| The status says *Ran past the end of the program* | The program has no loop or `SJMP $` at the end. Add one |
| An LED does not light when expected | An LED shows the **pin** level. If a module or a switch holds the pin low, it stays low |
| An input port always reads 0 | Write `1` to the port latch first, for example `MOV P1,#0FFH` or `SETB P2.2` |
| The stepper does not move | Check the coil sequence and keep at least 1 ms between steps. The panel prints the reason |
| A delay takes too long | Use the Turbo speed, or shorten the delay for practice |
| The page looks different from the screenshots offline | The two fonts load from Google Fonts. Offline, the browser uses system fonts instead |

---

## Licence

Released under the [MIT Licence](LICENSE). You may use, copy, modify and share it freely for teaching and research, provided the copyright notice is kept.

## Credits

**Developed by Dr. R. Senthilkumar**
Assistant Professor, Department of Electronics and Communication Engineering
Government College of Engineering Erode

If you use this software in a course or publication, please credit the author and the institution.
