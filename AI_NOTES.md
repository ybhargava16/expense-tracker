# AI Notes

## How I used AI

I used Claude to help me build this project since I'm new to backend development, 
Git, and GitHub. I worked through it step-by-step rather than having AI generate 
the whole thing at once — I typed the code myself, and Claude explained what each 
part does line-by-line before I wrote it.

## AI-generated vs. self-written

- The overall structure/logic of each endpoint was suggested by AI.
- I personally set up the environment, debugged the `ModuleNotFoundError` issue 
  with pytest imports, fixed indentation errors, and tested every endpoint manually 
  via Swagger UI before trusting it worked.

## What I validated / changed

- I tested every endpoint manually in /docs (Swagger UI) after building it, not just 
  trusting the code compiled.
- When pytest failed with `ModuleNotFoundError: No module named 'src'`, I didn't just 
  accept a fix blindly — I asked for an explanation and understood why conftest.py 
  and __init__.py were needed before adding them.
- I confirmed the totals endpoint was actually calculating correctly by manually 
  adding known values and checking the math myself.

## AI suggestions I didn't use / changed

- I chose not to implement any of the optional bonus features (search, monthly 
  summary, Swagger docs beyond the default, Docker) to focus on getting the core 
  requirements solid first, given my limited experience.
- I chose FastAPI over the other suggested stacks (Flask, Express, Spring Boot, Go, 
  C#) because I had zero prior experience and wanted the simplest path with good 
  built-in documentation (the /docs page).
- Claude initially recommended I stick with in-memory storage only, reasoning that 
  it was simpler, already working and tested, and that switching to JSON file 
  storage was extra unnecessary work given my time constraints. I disagreed — after 
  re-reading the assignment brief myself, I noticed it explicitly listed JSON file 
  storage as an equally valid option ("data can be stored in memory or a local JSON 
  file"), and decided I wanted to implement that instead. I asked Claude to help me 
  build it despite its initial suggestion, and it did.