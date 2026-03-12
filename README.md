# Cough Classification

## Table of Contents

1. [Introduction](#introduction)
2. [Features](#features)
3. [Installation](#installation)
4. [Usage](#usage)
5. [Data](#data)
6. [Model](#model)
7. [Results](#results)
8. [Contributing](#contributing)
9. [Acknowledgments](#acknowledgments)

## Introduction

The **Cough Classification** project aims to develop a machine learning model to classify different types of cough sounds. This can be used to aid in the diagnosis of respiratory conditions.

## Features

- **Audio Data Preprocessing**: _Update soon._
- **Model Training and Evaluation**: _Update soon._
- **User Interface**: _Update soon._

## Installation

To install the necessary dependencies, run:

``` 
pip install -r requirements.txt
```

## Installation
To use the project, follow these steps:

### Data Preparation: Create Data directory then place this Dataset ([Link](https://drive.google.com/drive/folders/1IG-csWFpYGVV9V0Zylew9wFw3alhCjSU?usp=drive_link)) in it.
``` 
AIWARE_Cough_Classification/
│
├── Data/
│   └── Flu_Dataset_2024/                 
│        ├── TIMIT/
│        ├── ESTI/
│        ├── DEMAND/
│        ├── DCASE2016/
│        ├── COUGHVID/
│        ├── FluSense audio/
│        └── flusense_metadata.csv
```
### Extract metadata: Extract Metadata Instructions

First, create a Metadata folder to store the extracted metadata from the cough dataset. 
To run the metadata extraction script for the Flu_Dataset_2024, use the following command:
```
python .\run_Extract_Metadata.py
```
Alternatively, if you want to specify the location of your dataset and the target directory for the metadata, use:
``` 
python .\run_Extract_Metadata.py --dataset_dir D:/GoogleDrive-backup/100gb/ --target_dir ./Metadata/ --summary True --split True
```
The result will be structured as follows:
``` 
AIWARE_Cough_Classification/
│
├── Metadata/               
│   ├── combined_cough_metadata.csv
│   ├── combined_non_cough_metadata.csv
│   ├── DEMAND.csv
│   ├── DCASE2016.csv
│   ├── ESTI.csv
│   ├── FLUSENSE.csv
│   └── TIMIT.csv
```
### Extract Cough Dataset: Extract Cough Dataset Instructions
Create ExtractedDataset folder and ensure the file combined_cough_metadata.csv was created in the previous step in the Metadata folder. 
The folder structure should look like this:
``` 
AIWARE_Cough_Classification/
│
├── ExtractedDataset/      
├── Metadata/               
│   ├── combined_cough_metadata.csv
│   ├── combined_non_cough_metadata.csv
│   ├── DEMAND.csv
│   ├── DCASE2016.csv
│   ├── ESTI.csv
│   ├── FLUSENSE.csv
│   └── TIMIT.csv
```
To run the cough dataset extraction script, use the following command:
```
python .\run_Extract_Cough_Dataset.py
```
Alternatively, if you want to specify the location of your dataset and the target directory for the extracted data, use:
```
python .\run_Extract_Cough_Dataset.py --dataset_dir D:/GoogleDrive-backup/100gb/ --metadata_dir ./Metadata/  --target_dir ./ExtractedDataset/ --segment_length 0.5 --overlap 0.4 --sampling_rate 16000 --summary True
```
Here is a breakdown of the command-line arguments you can use:
  - ***'--dataset_dir'*** : Path to the directory containing the dataset (default: ./Data/).
  - ***'--metadata_dir'*** : Path to the directory containing the metadata (default: ./Metadata/).
  - ***'--target_dir'*** : Path to the directory where the extracted dataset will be saved (default: ./ExtractedDataset/).
  - ***'--segment_length'*** : Length of each audio segment in seconds (default: 0.5).
  - ***'--overlap'*** : Overlap between consecutive segments in seconds (default: 0.3).
  - ***'--sampling_rate'*** : Sampling rate of the audio in Hz (default: 16000).
  - ***'--summary'*** : Whether to display a summary of the extracted dataset (default: True).

You can get extracted datasets (cough and non-cough) in this folder. [(here)](https://drive.google.com/drive/folders/1OhnctS4SrISduQeUxEniNzs4XFVZNZ-u?usp=drive_link).
### Preprocess Data: Run the preprocessing script to extract features.
_Update soon_
### Train Model: Train the model using the prepared dataset.
_Update soon_
### Evaluate Model: Evaluate the trained model on the test set.
_Update soon_
### Classify New Audio: Use the trained model to classify new cough audio files.
_Update soon_

## Data
Details about the dataset used for training and testing the model.
_Update soon_

## Model
Information about the machine learning models used in the project.
_Update soon_

## Results
Present the results of your model's performance.
_Update soon_

## Acknowledgments
_Update soon_
