# Advent of Code

Each day's solution is independent. Run it from its folder with `uv run`,
pointing `--project` at the project root so it uses the project's dependencies:

```sh
cd src/day-1
uv run --project ../.. python main.py
```

Put that day's input beside its solution file. For example, Day 1 reads
`./id-list.csv` from `src/day-1`.

Add packages to the project with `uv add <package>`. To work on another day,
create a folder such as `src/day-2/`, put its solution and input there, then run
it directly:

```sh
cd src/day-2
uv run --project ../.. python main.py
```
