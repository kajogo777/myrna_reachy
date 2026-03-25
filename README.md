# 🤖 Myrna's Reachy Robot

**Make a robot move with code you write yourself!**

This project lets you control a [Reachy Mini](https://github.com/pollen-robotics/reachy-mini) robot using Python. You'll tell the robot how to move its head, wiggle its antennas, and turn its body — all by writing a few lines of code.

Don't have a real robot? No problem! You can run everything in **simulation mode** and watch a virtual robot on your screen.

---

## What You'll Need

Before we start, make sure you have these on your computer:

| What | Why You Need It |
|---|---|
| **A Mac, Windows, or Linux computer** | To write and run your code |
| **Python 3.11 or 3.12** | The programming language we'll use |
| **A terminal (command line)** | Where you'll type commands to run your code |

> **🤔 What's a terminal?**
> It's a program where you type commands instead of clicking buttons.
> - **Mac**: Open the app called **Terminal** (search for it in Spotlight with `Cmd + Space`)
> - **Windows**: Open **PowerShell** (search for it in the Start menu)
> - **Linux**: Open **Terminal** from your apps

---

## Setup (Step by Step)

### Step 1: Download this project

If you have [Git](https://git-scm.com/) installed, open your terminal and type:

```bash
git clone <this-repo-url>
cd myrna_reachy
```

> **Don't have Git?** You can also download the project as a ZIP file and unzip it.

### Step 2: Install the `uv` tool

`uv` is a tool that helps us install everything our project needs. Copy and paste this into your terminal:

**Mac / Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Close your terminal and open a new one so the `uv` command works.

### Step 3: Install the project

Make sure you're inside the `myrna_reachy` folder, then run:

```bash
uv sync
```

This downloads all the code libraries the project needs. It might take a minute — that's normal!

### Step 4: Start the robot (simulation mode)

We need to start the robot's "brain" first. This runs in the background and talks to the robot (or the simulator).

```bash
uv run reachy-mini-daemon --sim
```

You should see a window pop up with a **virtual robot**. Keep this terminal open!

> **🔌 Have a real Reachy Mini plugged in via USB?** Run `uv run reachy-mini-daemon` (without `--sim`) instead.

### Step 5: Run your code!

Open a **second terminal window**, go to the same folder, and run:

```bash
uv run main.py
```

**Watch the robot tilt its head side to side 3 times!** 🎉

---

## Understanding the Code

Open `main.py` in any text editor and take a look:

```python
with ReachyMini(media_backend="no_media") as mini:
    reset_target(mini)

    for _ in range(3):
        mini.goto_target(
            head=create_head_pose(roll=20),
            duration=1.0,
        )

        mini.goto_target(
            head=create_head_pose(roll=-20),
            duration=1.0,
        )

    reset_target(mini)
```

Here's what each part does:

| Code | What It Means |
|---|---|
| `ReachyMini(...)` | Connect to the robot |
| `reset_target(mini)` | Move the robot back to its starting position |
| `for _ in range(3):` | Do the next thing **3 times** |
| `create_head_pose(roll=20)` | Tilt the head 20 degrees to the right |
| `create_head_pose(roll=-20)` | Tilt the head 20 degrees to the left |
| `duration=1.0` | Take 1 second to do the movement |

---

## Try Changing Things!

Here are some fun experiments. Edit `main.py`, save it, and run `uv run main.py` again to see what happens!

### 🔄 Change the number of tilts

```python
for _ in range(10):  # now it tilts 10 times!
```

### ⬆️ Make the robot look up and down

```python
mini.goto_target(
    head=create_head_pose(pitch=15),  # look up
    duration=1.0,
)

mini.goto_target(
    head=create_head_pose(pitch=-15),  # look down
    duration=1.0,
)
```

### 🔀 Turn the robot's body

```python
mini.goto_target(
    body_yaw=np.deg2rad(30),  # turn body 30 degrees
    duration=1.0,
)
```

### 📡 Wiggle the antennas

```python
mini.goto_target(
    antennas=np.deg2rad([45, -45]),  # antennas go opposite ways
    duration=0.5,
)
```

### 🚀 Make it faster or slower

```python
duration=0.3,  # super fast!
duration=3.0,  # super slow
```

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `command not found: uv` | Close your terminal and open a new one. If it still doesn't work, re-run the install command from Step 2. |
| `uv sync` shows errors | Make sure you have Python 3.11 or 3.12 installed. Check with `python3 --version`. |
| No simulator window appears | Make sure you ran `uv run reachy-mini-daemon --sim` in a separate terminal first. |
| `Connection refused` error | The daemon isn't running. Go back to Step 4 and start it. |
| Robot doesn't move | Make sure you're running `main.py` in a **different** terminal than the daemon. |

---

## What's Next?

Once you're comfortable changing the code, try these challenges:

1. **Make the robot dance** — combine head tilts, body turns, and antenna wiggles into a sequence
2. **Make a greeting** — have the robot nod "yes" when it starts up
3. **Create a pattern** — make the robot trace a figure-8 with its head

Check out the [Reachy Mini SDK docs](https://huggingface.co/docs/reachy_mini/SDK/python-sdk#basic-control--gototarget-) to discover more things you can do!

---

## Project Files

| File | What It Is |
|---|---|
| `main.py` | Your code — this is what you edit! |
| `pyproject.toml` | Lists the libraries the project needs |
| `uv.lock` | Keeps track of exact library versions (don't edit this) |
| `.gitignore` | Tells Git which files to ignore |
