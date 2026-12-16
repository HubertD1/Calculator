# Calculator
A Python 3 calculator used from the Terminal

## Acceptance crtieria
all four operations should work: add, divide, subtract, multiply
    - these should work regardless of whitespace as they should be trimmed
    - an UNKNOWN_OPERATION error should show if it isnt one of the listed operations
    - the operations should be case-sensitive.
    - the divide operator cant divide a number by 0 and will output a DIVISION_BY_ZERO error
operands shouldnt contain more than 3 decimal places and should be within the -1000 to 1000 range.
    - these should work regardless of whitespace
    - an INVALID_NUMBER error should show if the number doesnt match these requirements.
a row inside a CSV which causes an error shouldnt cause further rows in the file to not be processed

## Setup and requirements
this project was made with python, local 3.12.3, CI 3.11, container 3.11 and pytest for testing. Docker is required to run the container.
install pytest for a fresh setup using "python3 -m pip install -r requirements-dev.txt"
in the repository root, activate the lab enviroment using the command "source /opt/python-venv/sccm-4910/bin/activate"
run the tests with the check script using the command "./scripts/check.sh"
the script exit status should be 0 if all the test pass, it should be nonzero if the tests dont all pass.

## Install the local pre-commit hook
the hook will run the check script before each commit, and if the check script fails, then the commit wont go through. enable the hook by inputting these command in the repository root:
    chmod +x hooks/pre-commit
    cp hooks/pre-commit .git/hooks/pre-commit
    chmod +x .git/hooks/pre-commit
the hook is a local check, Github actions will still run checks on pushes and pull requests.

## Docker usage
the docker image uses python 3.11 and is tagged calculator:coursework. build it while in the repository root using the command "docker build -t calculator:coursework .".
the docker command ran through Podman 4.9.3
these runs below mount the input data in the repositories data/ folder and the evidence/ folder. Result CSVs and logs are outputted into the evidence/ folder.
run 1:
docker run --rm \
  -v "$PWD/data:/data:ro" \
  -v "$PWD/evidence:/evidence" \
  calculator:coursework \
  python3 /app/batch_runner.py /data/normal.csv /evidence/docker-normal.csv \
  > evidence/docker-normal.log 2>&1
run2:
docker run --rm \
  -v "$PWD/data:/data:ro" \
  -v "$PWD/evidence:/evidence" \
  calculator:coursework \
  python3 /app/batch_runner.py /data/mixed.csv /evidence/docker-mixed.csv \
  > evidence/docker-mixed.log 2>&1
docker version and OS i used: Linux Ubuntu 24.04.5 LTS with podman engine 4.9.3

## What it will do
Add, subtract, multiply and divide two numbers; display the result. It also processes csv files with multiple calculations. it should also report input errors and process normal and mixed csv batches.

## How to run it
Run: python3 calculator.py
OR Run: run.sh
Enter the first number, operator (+ - * /), then second number.
The program prints Result: followed by the answer

## How to quit the program
Press Ctrl + C to exit program

## How to test the project
Run ./scripts/check.sh in the calculator folder
should result in all the functions being tested which can each pass or fail.
check the exit status using echo $? and if all tests pass it should be 0, otherwise it should be non zero.

## Batch calculator description.
It reads rows of calculations from a CSV and writes a results CSV, if there an error in a calculation, it reports it and continues processing later rows.
to run the calculator through a batch, you need to be in the repository root and use a command with this template: python3 batch_runner.py [path to data csv file] [path you wish to store your results in], for example I used:
python3 batch_runner.py data/normal.csv evidence/results.csv
python3 batch_runner.py data/mixed.csv evidence/mixed-results.csv
however these native examples dont save logs, unlike the container examples which do.

## Dockerfile explanation
"FROM docker.io/library/python:3.11-slim" selects the base image which provides python 3.11
"WORKDIR /app" sets the /app folder as the working directory in the image.
each "COPY ... ." copies the project file into the /app folder in the image.
theres no CMD. the "docker usage" section contains the commands that need to be run.


## AI use declaration
ChatGPT AI has been used to help suggest ideas and solutions to problems during developement. However all written scripts are written by myself.

## Reuse acknowledgement
I reused the following :
- my lab "Calculator" repository and git history.
- calculator.py with its four operation functions.
- existing tests for calculator.py
- the supplied batch_runner.py, the EVIDENCE.md and README.md template.
- my dockefile from the lab was adapted to match the coursework.

## Smoke test status
Smoke test hasn't been implemented.

## Release notes
- Completed process_calculation function to handle four operations and return errors for invalid inputs.
- Added pytest tests for the batch_calculator to test behaviour.
- Added scripts/check.sh to run checks and a pre-commit hook to block any commits that fail the checks.
- Added a dockerfile and .dockerignore. and also ran the normal and mixed CSV calculations in a container.
