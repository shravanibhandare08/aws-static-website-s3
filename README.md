# Automated Static Website Hosting Using AWS SDK

## 1. Project Objective

The objective of this project is to deploy a static HTML, CSS and JavaScript website to Amazon S3 using Python and the boto3 AWS SDK.

The Python program automatically creates the S3 bucket and uploads the website files.

## 2. AWS Services Used

- Amazon S3
- IAM
- Python
- boto3

## 3. Technologies Used

- HTML
- CSS
- JavaScript
- Python
- boto3

## 4. Architecture

The project uses Python and boto3 to upload website files to Amazon S3.

Users access the deployed website through the S3 static website endpoint.

Architecture:

User / Browser
       |
      HTTP
       |
       v
Amazon S3
       ^
       |
Upload using Python + boto3
       |
deploy.py

## 5. Website Files

The website contains:

- index.html
- style.css
- script.js

## 6. Implementation Steps

1. Created a simple static website using HTML.
2. Added CSS styling.
3. Added JavaScript functionality.
4. Installed Python.
5. Installed the boto3 library.
6. Configured AWS CLI credentials.
7. Created an Amazon S3 bucket using Python.
8. Uploaded website files using boto3.
9. Enabled S3 static website hosting.
10. Configured the required bucket permissions.
11. Tested the website using the S3 website endpoint.

## 7. Website Features

- Simple homepage
- CSS styling
- JavaScript button
- Static website hosting
- Automated file upload using Python and boto3

## 8. How to Run the Project

### Step 1: Install boto3

```bash
pip install boto3