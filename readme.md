# MLOps Task

## Build
docker build -t mlops-task .
## Run
docker run --rm mlops-task

## Output
- Prints final metrics JSON to stdout
- Generates metrics.json
- Generates run.log

## Exit Code
0 → success  
Non-zero → failure