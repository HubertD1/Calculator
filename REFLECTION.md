# Reflection

## Design decision
Inside batch_calculator.py, i chose to do an operator check, then an operand (input) check. and later do the calculations. and within the division calculation i include an if statement for whether the 2nd input is 0. This fits the requirements of the coursework as during each check there is a possibility for an error to be returned. Because operators are checked, then inputs, and lastly division. it is impossible for the errors to be checked in a different order which fits the requirements.

## Tests and failure diagnosis
I ran the test_add() function in test_batch_calculator.py to assert that adding 4 and 6 will get ("OK", 10, "") in the process_calculation() function. the test raised NotImplementedError because the function wasn't yet implemented. After I implemented my code into the process_calculation() function, the test returned a pass even though the test assertion was unchanged because the process_calculation() function returned the expected ("OK", 10, "") values after the fix. The test was on commit with hash 2aa72bc9289812365e222000b60e590ca75ccfd1.

## Local checks and CI
To make the checks repeatable and run them in Github. I first created the shared check script which i made move to the root of the repository and run pytest. I then changed CI.yml to run the check script rather than pytest directly. Then I connected a local hook to the check script and copied it into .git/hooks/pre-commit. When i tried to commit with a failing test, the hook blocked the commit, after fixing the failing test, the commit went through. after the commit went through i got an error on one of my runs due to a "permission denied" error, which i had to enable scripts/check.sh to be executable for it to work. The commit hash for this error was 23532f661ca686353f6ac8052c1442cb224209ea.

## Container work
I created a docker image using python:3.11-slim. then i set the /app folder as the working directory and i copied in the calculator files required to run the program. I mounted the data/ folder as read only so that the container could use the CSV files that contain all the required calculations. And i also mounted evidence/ folder to be used as a place to store the results. I then compared the container ran results compared to my natively ran results and there was no differences, which made me believe that the program runs correctly in both enviroments. I used Podman 4.9.3 on Ubuntu 24.04.5. I wasn't sure how to implement a smoke test unfortunately so that is missed out. 

## Next Improvement
An improvement i could make is to learn about smoke tests and implement them in my project, this would be useful as a smoke test would check that my built container can process a CSV properly, not just that the python functions pass tests. 
I could also improve my README.md to be structured more in order of what the user is meant to do. For example, the "how to test the project" section could be moved higher up into the README as it will be one of the first things a user would want to do
