# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: c7ad1e24798ac5848c3ea5a22720e7c41156a863 (commit after testing failed test: f6e5104cc9651ddd59ee408b14ceeb3ace44c0e8)
- Reused lab files, tests and examples: [identify and acknowledge] i re-used the working directory from the labs and my calculator.py file which contains 5 functions, 4 for each mathematical operation ( + - * / ) and 1 function for circle area. Im also using the provided pytest to test my functions and output a pass or fail
- Feature branch and PR: [name, URL and saved PR file in evidence/] name : run CI on coursework branch, URL: https://github.com/HubertD1/Calculator/pull/4, screenshot in evidence/beforeCommitEvidence folder called "PR1".
- Self-review: [what you checked in the diff and the outcome] I set up my working directory to include batch_calculator and the processcalculation() function. i have tested whether a fail test on the function works and i recieve a NotImplementedError. after ensuring that the test works, I completed the Processcalculation() function and the same tests pass. i committed my changes and pushed them to github

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R number, test file/function] R1, test_batch_calculator.py function test_add()
- Expected result and actual failure: [your explanation] the expected result is ("OK", 10, "") for adding 4 and 6. before implementation it didnt give this result and gave the error NotImplementedError, causng 1 error and 6 passes (from the tests i previously had in my calculator). after implementation. the expected result was achieved and all tests passed.
- Before/fix commits: [hashes] before commit: 2aa72bc9289812365e222000b60e590ca75ccfd1, fix commit: 6f2bfe644fb7d58a2d37f063116f84d8b80ce4ae 
- Failing/passing local runs: [commands, outcomes and saved log paths] the outcomes are stored in evidence/local-before.txt and local-after.txt . both of their outputs are from when i ran the command python3 -m pytest -v.
- Failing/passing CI runs: [URLs, matching commit hashes and saved files in evidence/] the commit which adds more batch calculator tests (hash: 3ba8a3a55c8a080d25147398866206980d5b9839) passes all CI tests. I forgot to add whitespace test so i added them in the next commit. CI tests passed (hash: 04be4ef1ecdf287dc4da8b0c93d6359c4d8be257). evidence/beforeCommitEvidence/PR1.png contains an image on the right for the failes CI run.
- CI diagnosis: [event, runner, job, failed step and useful log message] trigger: on push, runner: in .github/workflows/ci.yml runs on ubuntu-latest, job: tests, failed step: Run the tests, useful log: NotImplementedError: Complete process_calculation for the coursework.
- Cause and implementation fix: [explain what changed and why] CI setup ran as expected, and pytest ran the test. however process_calculation raided the NotImplementedError. i fixed this by calling the correct calculator function based on the inputs and also narrowing down the valid input range, by trimming whitespace, limiting numbers to 3 decimal places, and adding a -1000 to 1000 range. when i ran the same pytest after implementing the process_calculation, the tests passed.

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI] check script is in scripts/check.sh. i run check.sh locally by using the command ./scripts/check.sh. and CI runs it in github as i modified the ci.yml to run check.sh. 
- Prerequisites and hook installation: [commands or README reference] check.sh needs the packages in requirements-dev.txt as well as python 3.11. i installed a local hook using chmod +x hooks/precommit.
- Blocked commit attempt: [short transcript, base commit and working-tree state] i changed test_add to fail a test and tried committing it to see if it would get blocked as the check wouldnt pass. the new commit didnt go through as the message i put with the commit, "verify hook blocks failing test", didnt end up showing in github. the base commit was "fd97591274a4ae5c977946e7b3ae45e2d3840886". and the working-tree state was:
"On branch coursework
Your branch is up-to-date with 'origin/coursework'.

Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	new file:   evidence/RunChecksPass.png
	new file:   hooks/pre-commit
	modified:   test_batch_calculator.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	savedhashes.txt"
- Permitted commit after the fix: [short transcript and resulting hash] after fixing the error in test_add, i tried committing again with a different message. the commit successfully went through with all tests passed. the resulting hash is "5eb4ec2c993f1e7e4ab7b2b20309be05d24268a1". the result of the command "git commit -m "Add pre-commit hook for check.sh"" was "[coursework 5eb4ec2] Add pre-commit hook for check.sh
 3 files changed, 20 insertions(+), 5 deletions(-)"
- Hook limitations and independent CI checks: [your explanation] the hook is only local to this project on my computer, a fresh clone will need to install the hook again. the hook can also be disabled, so it doesnt offer full protection.

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths] commands i used to run natively: "python3 batch_runner.py data/normal.csv evidence/results.csv" for normal and then i ran the command "python3 batch_runner.py data/mixed.csv evidence/mixed-results.csv" for mixed. the output paths for normal/mixed runs was the evidence folder in the repository with files names "results.csv" and "mixed-results.csv" for normal and mixed respectively.
- Container build/run commands and image tag: [README reference or commands]i wrote the projects dockerfile and .dockerignore. I also built the docker with "docker build -t calculator:coursework .". build and run commands are in README.md under ##Docker usage heading. Image tag: calculator:coursework. 
- Input/output transfer: [how files enter and leave the container] the container read the CSVs from the data folder in the repository and wrote the results CSVs into the evidence folder in the respository.
- Mixed-run interpretation: [summary, one error and later successful records] in the mixed run there were 8 calculations in total, 4 completed successfully and 4 gave errors. for example row 2 gave the error "DIVISION_BY_ZERO" and row 3 continued to be processed and calculated correctly.
- Python version and Docker environment: [what you used] docker "Emulate Docker CLI using podman. Create /etc/containers/nodocker to quiet msg. podman version 4.9.3". Python "Python 3.12.3"

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]hash: 12ae40f4e1ed8990b484c9b2dbec0ebb99c89365, URL: https://github.com/HubertD1/Calculator/actions/runs/49646458206, 
- Test gate, image build and smoke-test outcomes: [steps and results] ./scripts/check.sh passed, however the workflow didnt build and image or run a smoke test as I haven't implemented it
- Smoke fixture and expected-output check: [paths and what is asserted] Not implemented
- Failure handling: [why failed tests stop the build and wrong output fails CI] Not implemented

## 6. Reproduction notes

- Checkout tested during development: [commit] hash: 957ca7cd821f83690ede4306274763e510d7b105, cloned into a folder called "calculator-repro"
- Documented setup and commands tried: [README reference] I followed the README.md. and did these steps in order:
1. created a clone of the repository and activated the enviroment with the command provided under "setup and requirements" and got no error.
2. ran the check script command under the "how to test the project" section, and the check ran successfully and passes.
3. ran the two native batches with the commands from the "batch calculator description" section, they ran successfully.
4. then installed the pre-commit hook using the commands under the "Install the local pre-commit hook" section.
5. built the image and run both container commands under the "Docker usage" section. both commands ran and worked as expected.
6. compared the native and container CSVs using diff -u command and the two filepaths to the files.

- Outcome and any limitations: [your results] all commands worked in the README.md . The container CSVs and the native CSVs were matching meaning both methods of calculation worked. pytest was already installed after cloning the repository. a limitation of this project is that I didn't implement the smoke test so that was unavailable.

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
