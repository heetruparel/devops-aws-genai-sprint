# 30-Day DevOps, AWS & GenAI Sprint

Sprint Owner: Heet Devendra Ruparel (Feature Branch Update)

---

## Case Study 1: Eliminating CI Pipeline Bottlenecks with Parallel Stages

### 1. The Bottleneck (Sequential Execution)
In a traditional sequential CI pipeline, stages execute one after another (Checkout -> Python Lint -> Bash Lint -> Unit Tests). If each validation stage takes 3 minutes, total feedback time is **12+ minutes** even when linting Python and validating Bash have zero dependency on each other.

### 2. The Solution (Declarative parallel Block)
Jenkins Declarative Pipelines allow independent tasks to run concurrently across executor threads or worker agents using the parallel directive:

```groovy
stage('Static Analysis & Linting') {
    parallel {
        stage('Python Lint') {
            steps { sh 'python3 -m py_compile day3/system_audit.py' }
        }
        stage('Bash Syntax Check') {
            steps { sh 'bash -n day2/health_monitor.sh' }
        }
    }
}
```

### 3. Architectural Impact & Trade-offs
* **Reduced Feedback Loop:** Total stage duration drops from the sum of all stages to the duration of the slowest parallel branch.
* **Fail-Fast Behavior:** Adding `failFast true` inside `parallel` immediately aborts sibling branches if any single check fails, saving compute resources.
* **Resource Trade-off:** Parallel execution increases peak CPU/RAM usage on a single node, making Controller-Agent separation essential at scale.
