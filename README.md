# Gmail Pub/Sub Notifier

This project provides a simple and efficient way to receive real-time notifications for new emails in a Gmail account using Google Cloud Pub/Sub.

## Project Overview

The application authenticates with the Gmail API, sets up a Pub/Sub subscription, and listens for notifications. When a new email arrives, the application extracts and displays key information, such as the sender, recipient, subject, and a snippet of the email body.

## Features

*   **Real-time Notifications:** Get instant notifications for new emails.
*   **Easy Configuration:** Set up the application with just a few environment variables.
*   **Extensible:** The code is modular and can be easily extended to add more features, such as email filtering and automated responses.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/your-repository.git
    cd your-repository
    ```

2.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up your Google Cloud project:**
    *   Create a new project in the [Google Cloud Console](https://console.cloud.google.com/).
    *   Enable the Gmail API and the Pub/Sub API.
    *   Create a Pub/Sub topic and subscription.
    *   Create a service account and download the credentials as a JSON file.

4.  **Configure the environment variables:**
    *   `GOOGLE_CLOUD_PROJECT`: The ID of your Google Cloud project.
    *   `PUB_SUB_TOPIC`: The name of your Pub/Sub topic.
    *   `PUB_SUB_SUBSCRIPTION`: The name of your Pub/Sub subscription.

## Usage

1.  **Run the application:**
    ```bash
    python pub_sub_listener.py
    ```

2.  **Authenticate with Gmail:**
    *   The first time you run the application, you will be prompted to authenticate with your Gmail account.
    *   A `token.pickle` file will be created to store your credentials for future runs.

3.  **Receive notifications:**
    *   The application will now listen for new emails and display notifications in the console.

## Configuration

The application can be configured using the following environment variables:

*   `GOOGLE_CLOUD_PROJECT`: The ID of your Google Cloud project.
*   `PUB_SUB_TOPIC`: The name of your Pub/Sub topic.
*   `PUB_SUB_SUBSCRIPTION`: The name of your Pub/Sub subscription.

You can also modify the `SCOPES` variable in `gmail_client.py` to change the Gmail API permissions.
