pipeline{
    agent only

    stages{
        stage('Run Ml model'){
            steps{
                bat py -m pip install-requirements.txt
                bat py ml-pipeline.py
            }
        }
    }
    post{
        success(echo'SUCCESS-model validate'){
            failure(echo'FAILED-check logs')
        }
    }

}