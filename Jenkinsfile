pipeline {
    agent any

    stages {
        stage('1. Checkout & Env Check') {
            steps {
                echo '=== Stage 1: Verifying Workspace & Runtime ==='
                sh 'git log -1 --oneline'
                sh 'python3 --version'
            }
        }

        stage('2. Lint & Syntax Check') {
            steps {
                echo '=== Stage 2: Checking Python & Bash Syntax ==='
                sh 'python3 -m py_compile day3/system_audit.py'
                sh 'bash -n day2/health_monitor.sh'
            }
        }

        stage('3. Run System Audit') {
            steps {
                echo '=== Stage 3: Executing System Health Audit ==='
                dir('day3') {
                    sh 'python3 system_audit.py'
                    sh 'cat audit_report.json'
                }
            }
        }
    }

    post {
        always {
            echo '=== Post-Build: Archiving JSON Report ==='
            archiveArtifacts artifacts: 'day3/audit_report.json', fingerprint: true
        }
        success {
            echo 'PIPELINE PASSED: All checks and system audit succeeded!'
        }
        failure {
            echo 'PIPELINE FAILED: Check stage logs above for errors.'
        }
    }
}
