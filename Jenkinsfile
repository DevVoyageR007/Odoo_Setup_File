// ============================================================
// Jenkins CI/CD Pipeline - Smart Distribution ERP (Odoo 19)
// Triggers on merge to main/jihad_dev branch
// ============================================================

pipeline {
    agent any

    environment {
        // Docker & App Config
        IMAGE_NAME   = 'usl-smart-distribution-erp'
        CONTAINER    = 'sd_erp'
        PORT         = '8819'
        DB_USER      = 'distribution19'
        DB_PASSWORD  = 'distribution19'
        DB_HOST      = 'localhost'
        DB_PORT      = '5432'
        // Use server IP, not localhost — Jenkins container can't reach host via localhost
        HEALTH_HOST  = '182.160.110.105'
        // This path is inside the Jenkins container, mounted from host /opt/jenkins/
        ODOO_CONF    = '/opt/jenkins/odoo.conf'
        COMPOSE_FILE = 'docker-compose.yml'
    }

    // Only trigger on merge to main or jihad_dev
    triggers {
        pollSCM('*/2 * * * *')  // poll every 2 minutes
    }

    options {
        timeout(time: 60, unit: 'MINUTES')
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    stages {

        // -------------------------------------------------------
        // Stage 1: Checkout code from repository
        // -------------------------------------------------------
        stage('Checkout') {
            steps {
                echo '==> Checking out code...'
                checkout scm
                sh 'git log --oneline -5'
            }
        }

        // -------------------------------------------------------
        // Stage 2: Detect which custom addons changed
        // -------------------------------------------------------
        stage('Detect Changes') {
            steps {
                echo '==> Detecting changed addons...'
                script {
                    // Compare HEAD with previous successful build commit
                    def prevCommit = sh(
                        script: "git rev-parse HEAD~1 2>/dev/null || echo 'initial'",
                        returnStdout: true
                    ).trim()

                    env.CHANGED_ADDONS = sh(
                        script: """
                            if [ "${prevCommit}" = "initial" ]; then
                                # First build — update all custom addons
                                ls -1 custom_addons/ | paste -sd ','
                            else
                                # Find changed addon directories
                                git diff --name-only ${prevCommit} HEAD \
                                  | grep '^custom_addons/' \
                                  | cut -d'/' -f2 \
                                  | sort -u \
                                  | paste -sd ','
                            fi
                        """,
                        returnStdout: true
                    ).trim()

                    echo "Changed addons: ${env.CHANGED_ADDONS}"

                    if (env.CHANGED_ADDONS == '') {
                        echo 'No custom addon changes detected — skipping module update.'
                        env.SKIP_UPDATE = 'true'
                    } else {
                        env.SKIP_UPDATE = 'false'
                    }
                }
            }
        }

        // -------------------------------------------------------
        // Stage 3: Build the Docker image
        // -------------------------------------------------------
        stage('Build Image') {
            steps {
                echo '==> Building Docker image...'
                sh """
                    docker build \
                        -t ${IMAGE_NAME}:${BUILD_NUMBER} \
                        -t ${IMAGE_NAME}:latest \
                        .
                """
            }
        }

        // -------------------------------------------------------
        // Stage 4: Stop the existing container
        // -------------------------------------------------------
        stage('Stop Old Container') {
            steps {
                echo '==> Stopping old container...'
                sh """
                    docker stop ${CONTAINER} 2>/dev/null || true
                    docker rm   ${CONTAINER} 2>/dev/null || true
                """
            }
        }

        // -------------------------------------------------------
        // Stage 5: Run new container
        // -------------------------------------------------------
        stage('Run Container') {
            steps {
                echo '==> Starting new container...'
                sh """
                    docker run -d \
                        --name ${CONTAINER} \
                        --network host \
                        --restart unless-stopped \
                        -e TZ=Asia/Dhaka \
                        -v odoo-filestore:/var/lib/odoo \
                        -v ${ODOO_CONF}:/etc/odoo/odoo.conf:ro \
                        ${IMAGE_NAME}:${BUILD_NUMBER}
                """
            }
        }

        // -------------------------------------------------------
        // Stage 6: Wait for Odoo to be ready
        // -------------------------------------------------------
        stage('Health Check') {
            steps {
                echo '==> Waiting for Odoo to start...'
                sh """
                    echo 'Waiting for Odoo health endpoint...'
                    for i in \$(seq 1 90); do
                        if curl -sf http://${HEALTH_HOST}:${PORT}/web/health > /dev/null 2>&1; then
                            echo "Odoo is healthy after \${i} attempts!"
                            exit 0
                        fi
                        echo "Attempt \$i/90 — Odoo not ready yet..."
                        sleep 10
                    done
                    echo 'ERROR: Odoo did not become healthy in time!'
                    exit 1
                """
            }
        }

        // -------------------------------------------------------
        // Stage 7: Update changed Odoo modules
        // -------------------------------------------------------
        stage('Update Modules') {
            when {
                expression { env.SKIP_UPDATE != 'true' }
            }
            steps {
                echo "==> Updating changed modules: ${env.CHANGED_ADDONS}"
                sh """
                    docker exec ${CONTAINER} \
                        python3 odoo-bin \
                        -c /etc/odoo/odoo.conf \
                        -d Jenkin_TEST \
                        -u ${env.CHANGED_ADDONS} \
                        --stop-after-init \
                        --no-http
                """

                // Restart container after module update
                sh "docker restart ${CONTAINER}"
            }
        }

        // -------------------------------------------------------
        // Stage 8: Post-update health check
        // -------------------------------------------------------
        stage('Verify Deployment') {
            steps {
                echo '==> Verifying deployment...'
                sh """
                    for i in \$(seq 1 20); do
                        if curl -sf http://${HEALTH_HOST}:${PORT}/web/health > /dev/null 2>&1; then
                            echo "Deployment verified successfully!"
                            exit 0
                        fi
                        sleep 5
                    done
                    echo 'WARNING: Post-update health check failed!'
                    exit 1
                """
            }
        }

        // -------------------------------------------------------
        // Stage 9: Cleanup old images
        // -------------------------------------------------------
        stage('Cleanup') {
            steps {
                echo '==> Cleaning up old images...'
                sh """
                    # Remove dangling images (untagged from previous builds)
                    docker image prune -f

                    # Keep only last 3 tagged builds
                    docker images ${IMAGE_NAME} --format '{{.Tag}}' \
                        | grep -v latest \
                        | sort -n \
                        | head -n -3 \
                        | xargs -I {} docker rmi ${IMAGE_NAME}:{} 2>/dev/null || true
                """
            }
        }
    }

    // ===========================================================
    // Post-build actions
    // ===========================================================
    post {
        success {
            echo '==> Pipeline completed successfully!'
            echo "    Image: ${IMAGE_NAME}:${BUILD_NUMBER}"
            echo "    Container: ${CONTAINER}"
            echo "    Updated modules: ${env.CHANGED_ADDONS ?: 'none'}"
        }
        failure {
            echo '==> Pipeline FAILED! Attempting rollback...'
            script {
                // Try to restart the last known good container
                sh """
                    docker stop ${CONTAINER} 2>/dev/null || true
                    docker rm   ${CONTAINER} 2>/dev/null || true
                    docker run -d \
                        --name ${CONTAINER} \
                        --network host \
                        --restart unless-stopped \
                        -e TZ=Asia/Dhaka \
                        -v odoo-filestore:/var/lib/odoo \
                        -v ${ODOO_CONF}:/etc/odoo/odoo.conf:ro \
                        ${IMAGE_NAME}:latest \
                        || echo 'Rollback failed — manual intervention needed!'
                """
            }
        }
        always {
            cleanWs()
        }
    }
}
