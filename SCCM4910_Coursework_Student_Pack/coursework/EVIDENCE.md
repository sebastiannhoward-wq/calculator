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

- Starting commit: 6670ca15134d21a29ffe9b378f6d3f7d0b043e17
- Reused lab files, tests and examples: calculator.py, ci.yml, deployment.yml, release.yml, test_calculator.py, watch_deployment.py, check.sh, run.sh
- Feature branch and PR: branch name is: feature,url to evidence: file:///home/howardsn/h-drive/calculator/SCCM4910_Coursework_Student_Pack/coursework/pullRequest.png
- Self-review: roughly checked that I have the correct understanding of what the project is meant to be about and that I have the correct list of files I will use for the project [what you checked in the diff and the outcome]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: run on pytest, used test function test_missing_requirement and tests for missing operator
- Expected result and actual failure: expects a return of None, this occurs with missing inputs
- Before/fix commits: one commit on passed test: 9b4479f9c663e46b7be0943ba6504eceae4a3712
- Failing/passing local runs: manually did a test after changing the calculator subtract function to a plus
- Failing/passing CI runs: pushed an error on feature branch, ci.yml picked it up: github.com/sebastiannhoward-wq/calculator/actions/runs/49408734169/job/152077885854#step:5:59, commit hash: 1a7df838a4ae7c7b671cbabbeca8564fc0171d3b, files saved in evidence[URLs, matching commit hashes and saved in evidence
- CI diagnosis: on event of a push or pull request on any branch, a test is ran on github, runs on ubuntu-latest, job is to run tests, test failed on subtraction, github provided the check.sh output on failed test
- Cause and implementation fix: I just had to get rid of the part that specified that these tests are only ran on main, I also had an issue with multiple files of the same name in the same repository, which i fixed by not allowing the same name

## 3. Repeatable checks and local hook

- Common check script: check.sh is used to call the test, the tests have been added to test_calculator.py with a specific subroutine for the batch calculator
- Prerequisites and hook installation: both the check.sh script and pre-commit hook must have executable permissions
- Blocked commit attempt: I purposley changed the multiplication to a division in calculator.py then tested the script until it wouldn't allow the commit, commit before working: e2aec5b6c0f250efc640372530458cd2dba0f22d, branch ahead of origin by one commit still[short transcript, base commit and working-tree state]
- Permitted commit after the fix: fixed the multiplication function error, shown in commit: 5e3ab352512677ed2a606c8ff0b6152545c11822
- Hook limitations and independent CI checks: the hook can perform checks locally, so that errors don't make it all the way to github, ci checks can only take place once they have been pushed

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: command for mixed test: python3 batchrunner.py SCCM4910_Coursework_Student_Pack/coursework/data/mixed.csv output.csv (correct output recorded in output.csv)
command for normal test: python3 batchrunner.py SCCM4910_Coursework_Student_Pack/coursework/data/normal.csv output.csv (here the correct output was entered into output.csv also)
- Container build/run commands and image tag: for build: podman build -t eam:v.1.2.0 ., to run use: podman run --rm eam:v.1.2.0, the image tag should be v.1.2.0
- Input/output transfer: when they are put from the container to the image, they move into the /app directory, output.csv, output2.csv are made and the calculator files and the data directory and csv files are copied too and then all deleted after running
- Mixed-run interpretation: I had no errors, I had issues with getting the commands to run correctly in the dockerfile, but the containers and images work perfectly
- Python version and Docker environment: the python version was the same as the week 8 lab (python: 3.11-slim) and the docker environment was podman version 4.9.3

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
