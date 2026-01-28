## Placement Prediction – End-to-End ML Deployment Project

In this project, I built an end-to-end machine learning system that goes beyond just training a model. My main objective was to understand how a machine learning model can be taken from local development all the way to a fully automated, production-ready deployment using modern MLOps tools.

The model predicts whether a student will be Placed or Not Placed based on academic performance, technical skills, and other relevant attributes. More importantly, this project demonstrates how real-world ML systems are packaged, deployed, and continuously updated.

## Why I Built This Project

During my learning, I realized that most ML projects stop after training and evaluation. In real companies, however, models must be deployed, monitored, and updated automatically.
This project helped me understand:

- How to package ML code using Docker

- How to deploy models using AWS Lambda

- How to automate deployments using CI/CD pipelines

- How different services like Docker, ECR, Lambda, and Bitbucket connect together

## How the Project Works 

I start by developing and training the machine learning model locally. Once the model is trained and saved, I package the entire application—including the trained model, code, and dependencies—into a Docker image. This image is pushed to Amazon ECR, which acts as a container registry. AWS Lambda then pulls this image and uses it to serve predictions. Finally, Bitbucket CI/CD automates this entire process whenever I push new code.

## Local Model Training

I structured my code in a clean and modular way, separating data loading, preprocessing, training, evaluation, and prediction logic. I ensured there was no data leakage by fitting encoders and scalers only on training data.

To train the model locally, I simply run:

```
python main.py
```

This trains the model, evaluates it, and saves the final trained model to disk.

## Dockerizing the Application

Once the model is ready, I use Docker to package everything into a single container. This ensures that the application runs the same way on my local machine, in CI/CD, and in AWS.

To build the Docker image, I run:

```
docker build -t placement-ml .
```

## Using Amazon ECR

Amazon ECR is used to store Docker images so that AWS Lambda can access them.

First, I create the ECR repository:

```
aws ecr create-repository --repository-name placement-ml
```

Then I authenticate Docker with ECR:
```
aws ecr get-login-password --region us-east-2 \
| docker login --username AWS --password-stdin 388488971214.dkr.ecr.us-east-2.amazonaws.com
```

After authentication, I tag and push the image:

```
docker tag placement-ml:latest 388488971214.dkr.ecr.us-east-2.amazonaws.com/placement-ml:latest
```
```
docker push 388488971214.dkr.ecr.us-east-2.amazonaws.com/placement-ml:latest
```

At this point, my Docker image is securely stored in AWS.

## Deploying to AWS Lambda

I created an AWS Lambda function using the Container Image option. Instead of uploading code manually, Lambda pulls the Docker image directly from ECR.

Whenever I want to update Lambda with a new image, I run:

```
aws lambda update-function-code \
  --function-name placement-ml-lambda \
  --image-uri 388488971214.dkr.ecr.us-east-2.amazonaws.com/placement-ml:latest

```
The Lambda function receives JSON input, loads the trained model, and returns a prediction in JSON format.

## Automating Everything with CI/CD

To avoid manual deployment, I set up Bitbucket Pipelines for CI/CD. Whenever I push code to my deployment branch, the pipeline automatically:

- Builds a new Docker image

- Pushes it to Amazon ECR

- Updates the AWS Lambda function

The pipeline uses the following commands internally:

```
aws --version
```
```
aws ecr get-login-password --region $AWS_REGION \
| docker login --username AWS --password-stdin $AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com
```
```
docker build -t $ECR_REPO_NAME .
```
```
docker tag $ECR_REPO_NAME:latest \
$AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com/$ECR_REPO_NAME:latest
```
```
docker push \
$AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com/$ECR_REPO_NAME:latest
```
```
aws lambda update-function-code \
--function-name $LAMBDA_FUNCTION_NAME \
--image-uri $AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com/$ECR_REPO_NAME:latest
```

All sensitive information is stored as repository variables, which keeps credentials secure and makes the pipeline easy to maintain.

## Final Thoughts

Overall, this project gave me a strong understanding of how machine learning models are actually used in real-world systems, not just in notebooks. I learned that building a good model is only one part of the job; making it reliable, deployable, and easy to update is equally important. By using Docker, I ensured consistency across environments, and with Amazon ECR and AWS Lambda, I was able to deploy the model in a scalable and serverless way. Setting up CI/CD using Bitbucket Pipelines helped me automate the entire workflow, so any code change can be safely and quickly deployed without manual effort. This project improved my confidence in MLOps concepts and gave me hands-on experience with industry-level deployment practices, which I believe is essential for building production-ready machine learning solutions.