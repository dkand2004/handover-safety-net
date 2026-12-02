# Running the Claude arm on your own computer (Windows)

Why: your API key stays on your laptop in a git-ignored `.env` file and never goes into the cloud session.
Results (summaries and the printed numbers) contain no key and can be uploaded to the Claude Code session for scoring.

## One-time setup
1. Download the project: on GitHub open `dkand2004/handover-safety-net`, click **Code**, **Download ZIP**, then right-click the ZIP and **Extract All** (for example to `C:\Users\<your-name>\handover-safety-net`).
2. Open VS Code, **File > Open Folder**, choose the extracted `handover-safety-net` folder. Open a terminal: **Terminal > New Terminal** (PowerShell).
3. Check Python: `py --version` (any 3.10 or newer is fine).
4. Install the libraries: `py -m pip install anthropic python-dotenv pytest`
5. Create the key file with VS Code (not Notepad): in the Explorer panel click **New File**, name it exactly `.env` (starts with a dot, no `.txt`), and put ONE line in it: `ANTHROPIC_API_KEY=` followed directly by your key (no quotes, no spaces). Save with Ctrl+S. Never paste the key anywhere else.
6. Check the setup works (no key, no cost): `py -m pytest -q` (all tests should pass) and `py src/run_claude_arm.py` (a dry run that prints an estimate).

## The pilot (3 notes, hard stops of 3 calls and 50 US cents)
`py src/run_claude_arm.py --run --notes N05,N16,N18 --max-calls 3 --max-cost 0.50`

It prints the calls, the cost and the token counts. Then upload to the chat: the printed output (copy and paste it) and the three files in `results\claude_only\` (N05.md, N16.md, N18.md). Do NOT upload `.env`.

## Afterwards
Delete the key in the Console when the experiment ends, and delete the `.env` file.
