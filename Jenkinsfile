pipeline {
    agent any

    options {
        disableConcurrentBuilds()
        skipDefaultCheckout()
    }

    parameters {
        choice(name: 'PUNTO', choices: ['3','4','5','6','7','8','9','10','11','12','13'], description: 'Punto del laboratorio')
        string(name: 'REVISION', defaultValue: 'main', description: 'Commit a ejecutar')
        string(name: 'PYTHON_EXE', defaultValue: 'C:\\Python312\\python.exe', description: 'Python del agente Windows')
    }

    environment {
        MONGODB_URI = 'mongodb://localhost:27017/'
        MONGODB_NAME = 'biblioteca27_ci'
        PYTHONUTF8 = '1'
    }

    stages {
        stage('Recuperar revisión') {
            steps {
                script {
                    checkout scmGit(branches: [[name: params.REVISION]], userRemoteConfigs: [
                        [url: 'https://github.com/Lz1233/TopicosBI-proyecto-mongodb.git']
                    ])
                    def sha = bat(returnStdout: true, script: '@git rev-parse HEAD').trim()
                    def mensaje = bat(returnStdout: true, encoding: 'UTF-8',
                                      script: '@git -c i18n.logOutputEncoding=UTF-8 log -1 --format=%%s').trim()
                    if (params.REVISION ==~ /[0-9a-f]{40}/ && sha != params.REVISION) {
                        error('La revisión seleccionada no coincide con el checkout.')
                    }
                    currentBuild.displayName = '#' + env.BUILD_NUMBER + ' · Punto ' + params.PUNTO + ' · ' + mensaje
                    currentBuild.description = 'Commit ' + sha
                    echo 'Commit del punto: ' + sha + ' ' + mensaje
                }
            }
        }

        stage('Preparar entorno') {
            steps {
                bat 'if not exist myenv\\Scripts\\python.exe "%PYTHON_EXE%" -m venv myenv'
                bat 'myenv\\Scripts\\python.exe -m pip install -q -r requirements.txt'
            }
        }

        stage('Ejecutar y validar') {
            steps {
                script {
                    withEnv(['PUNTO_SELECCIONADO=' + params.PUNTO]) {
                        bat 'myenv\\Scripts\\python.exe notebook\\ejecutar.py "%PUNTO_SELECCIONADO%"'
                    }
                }
            }
        }
    }
}
