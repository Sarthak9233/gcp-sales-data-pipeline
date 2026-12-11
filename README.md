# Google Cloud Data Analytics Project

This repository contains code and configuration files for Google Cloud Data Analytics Project.This project demonstrates the integration of several GCP services to create an efficient and automated data pipeline for sales data. We'll show you how to:


## Overview

1. **Web Portal**: Built with Python Flask to allow users to upload sales data files.
2. **Storage**: Uploaded files are stored in a GCS bucket.
3. **Cloud Function**: Automatically triggered when a file is uploaded to the GCS bucket, extracts data from the file, and loads it into BigQuery.
4. **ETL Process**: Extract, Transform, Load process implemented to handle data from raw upload to processed state.

<img width="1138" height="616" alt="image" src="https://github.com/user-attachments/assets/7559f41b-ad00-4817-ada0-a0147e3a675d" />


##Architecture

<img width="1099" height="425" alt="image" src="https://github.com/user-attachments/assets/176d116c-2bcd-4cd3-840b-a0bee3470a1b" />
