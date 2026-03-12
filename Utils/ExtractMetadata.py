import os
import glob
import soundfile as sf
import pandas as pd
import random

def flusense_metadata(dataset_dir, target_dir):
    # Load the CSV file
    df = pd.read_csv(dataset_dir + "Flu_Dataset_2024/flusense_metadata.csv")

    # Add a new column 'directory' with the desired value
    df['directory'] = 'Flu_Dataset_2024/FluSense audio/'

    flusense_metadata_path = target_dir + "FLUSENSE.csv"

    # Write the updated dataframe to the CSV file
    df.to_csv(flusense_metadata_path, index=False)
    
    # Check if the file exists
    if os.path.exists(flusense_metadata_path):
        print(f"""--------------------- FLUSENSE dataset ---------------------\nTotal sample: {len(df)}\nSave file at: {flusense_metadata_path} | Successful""")   
    else:
        print(f"""--------------------- FLUSENSE dataset ---------------------\nTotal sample: {len(df)}\nSave file at: {flusense_metadata_path} | Failed""")   

def dcase2016_metadata(dataset_dir, target_dir):
    # Create a list to store the CSV data
    
    dcase2016_metadata_path = os.path.join(target_dir, "DCASE2016.csv")
    dcase2016_csv_data = []
    
    # Define the directory paths
    annotation_directory = dataset_dir + "Flu_Dataset_2024/DCASE2016/test/dcase2016_task2_test_public/annotation"
    sound_directory = dataset_dir + "Flu_Dataset_2024/DCASE2016/test/dcase2016_task2_test_public/sound/"
    sound_dir = "Flu_Dataset_2024/DCASE2016/test/dcase2016_task2_test_public/sound/"

    # Loop through all .txt files in the annotation directory
    for filename in glob.glob(os.path.join(annotation_directory, "*.txt")):
        with open(filename, "r") as file:
            # Read the file contents
            contents = file.read()
            # Split the contents into lines
            lines = contents.split("\n")
            # Extract the filename without extension
            wav_filename = os.path.splitext(os.path.basename(filename))[0] + ".wav"
            # Check if the audio file exists in the sound directory
            if os.path.exists(os.path.join(sound_directory, wav_filename)):
                # Loop through each line
                for line in lines:
                    columns = line.split("\t")
                    if len(columns) >= 3:  # Check if the line has at least 3 columns
                        start, end, label = columns[0], columns[1], columns[2]
                        dcase2016_csv_data.append([start, end, label, wav_filename, sound_dir])

    # Define the directory paths
    annotation_directory = dataset_dir + "Flu_Dataset_2024/DCASE2016/train_dev/dcase2016_task2_train_dev/dcase2016_task2_dev/annotation"
    sound_directory = dataset_dir + "Flu_Dataset_2024/DCASE2016/train_dev/dcase2016_task2_train_dev/dcase2016_task2_dev/sound"
    sound_dir = "Flu_Dataset_2024/DCASE2016/train_dev/dcase2016_task2_train_dev/dcase2016_task2_dev/sound/"

    # Loop through all .txt files in the annotation directory
    for filename in glob.glob(os.path.join(annotation_directory, "*.txt")):
        with open(filename, "r") as file:
            # Read the file contents
            contents = file.read()
            # Split the contents into lines
            lines = contents.split("\n")
            # Extract the filename without extension
            wav_filename = os.path.splitext(os.path.basename(filename))[0] + ".wav"
            # Check if the audio file exists in the sound directory
            if os.path.exists(os.path.join(sound_directory, wav_filename)):
                # Loop through each line
                for line in lines:
                    columns = line.split("\t")
                    if len(columns) >= 3:  # Check if the line has at least 3 columns
                        start, end, label = columns[0], columns[1], columns[2]
                        dcase2016_csv_data.append([start, end, label, wav_filename, sound_dir])

    # Define the directory paths
    sound_directory = dataset_dir + "Flu_Dataset_2024/DCASE2016/train_dev/dcase2016_task2_train_dev/dcase2016_task2_train/"
    sound_dir = "Flu_Dataset_2024/DCASE2016/train_dev/dcase2016_task2_train_dev/dcase2016_task2_train/"

    # Loop through all .wav files in the directory
    for filename in glob.glob(os.path.join(sound_directory, "*.wav")):
        # Get the file name without extension
        filename_without_extension = os.path.splitext(os.path.basename(filename))[0]
        # Remove the numbers from the file name
        label = ''.join(filter(str.isalpha, filename_without_extension))
        # Get the audio file length (assuming 44.1 kHz, 16-bit, mono)
        audio_length = int(os.path.getsize(filename) / (44100 * 2))
        # Append the annotation data
        dcase2016_csv_data.append([0, audio_length, label, filename_without_extension + ".wav", sound_dir])
    
    # Write the CSV data to a file
    with open(dcase2016_metadata_path, "w") as csvfile:
        csvfile.write("start,end,label,filename,directory\n")  # header
        for row in dcase2016_csv_data:
            csvfile.write(",".join(map(str, row)) + "\n")

    # Check if the file exists
    if os.path.exists(dcase2016_metadata_path):
        print(f"""--------------------- DSCASE dataset ---------------------\nTotal sample: {len(dcase2016_csv_data)}\nSave file at: {dcase2016_metadata_path} | Successful""")   
    else:
        print(f"""--------------------- DSCASE dataset ---------------------\nTotal sample: {len(dcase2016_csv_data)}\nSave file at: {dcase2016_metadata_path} | Failed""")    

def demand_metadata(dataset_dir, target_dir):
    # Create a list to store the CSV data
    demand_metadata_path = os.path.join(target_dir, "DEMAND.csv")
    demand_csv_data = []
    
    # Define the directory paths
    sound_directory = dataset_dir + "Flu_Dataset_2024/DEMAND"
    sound_dir = "Flu_Dataset_2024/DEMAND/"

    # Loop through all .txt files in the annotation directory
    for subdir in os.listdir(sound_directory):
        # Get the directory path and label (directory name)
        dir_path = os.path.join(sound_directory, subdir)
        label = subdir

        # Loop through each WAV file in the directory
        for file in glob.glob(os.path.join(dir_path, "*.wav")):
            # Extract the file name and directory path
            wav_filename = os.path.basename(file)
            sound_dir_path = sound_dir + subdir

            # Extract the audio length
            audio_info = sf.info(file)
            audio_length = audio_info.duration

            # Append the data to the list
            demand_csv_data.append([0, audio_length, label, wav_filename, sound_dir_path])

    # Write the CSV data to a file
    with open(demand_metadata_path, "w") as csvfile:
        csvfile.write("start,end,label,filename,directory\n")  # header
        for row in demand_csv_data:
            csvfile.write(",".join(map(str, row)) + "\n")

    # Check if the file exists
    if os.path.exists(demand_metadata_path):
        print(f"""--------------------- DEMAND dataset ---------------------\nTotal sample: {len(demand_csv_data)}\nSave file at: {demand_metadata_path} | Successful""")   
    else:
        print(f"""--------------------- DEMAND dataset ---------------------\nTotal sample: {len(demand_csv_data)}\nSave file at: {demand_metadata_path} | Failed""")   

def esti_metadata(dataset_dir, target_dir):
    # Create a list to store the CSV data
    esti_metadata_path = os.path.join(target_dir, "ESTI.csv")
    esti_csv_data = []
    
    # Define the directory paths
    sound_directory = dataset_dir + "Flu_Dataset_2024/ESTI"
    sound_dir = "Flu_Dataset_2024/ESTI/"

    # Loop through each WAV file in the sound directory
    for file in glob.glob(os.path.join(sound_directory, "*.wav")):
        # Extract the file name and label (file name without extension)
        wav_filename = os.path.basename(file)
        label = os.path.splitext(wav_filename)[0].replace("_bin", "")

        # Extract the audio length
        audio_info = sf.info(file)
        audio_length = audio_info.duration

        # Append the data to the list
        esti_csv_data.append([0, audio_length, label, wav_filename, sound_dir])

    # Write the CSV data to a file
    with open(esti_metadata_path, "w") as csvfile:
        csvfile.write("start,end,label,filename,directory\n")  # header
        for row in esti_csv_data:
            csvfile.write(",".join(map(str, row)) + "\n")

    # Check if the file exists
    if os.path.exists(esti_metadata_path):
        print(f"""--------------------- ESTI dataset ---------------------\nTotal sample: {len(esti_csv_data)}\nSave file at: {esti_metadata_path} | Successful""")   
    else:
        print(f"""--------------------- ESTI dataset ---------------------\nTotal sample: {len(esti_csv_data)}\nSave file at: {esti_metadata_path} | Failed""")   

def timit_metadata(dataset_dir, target_dir):
    timit_metadata_path = os.path.join(target_dir, "TIMIT.csv")
    timit_csv_data = []
    sound_directory = dataset_dir + "Flu_Dataset_2024/TIMIT"

    for dir in ["TEST", "TRAIN"]:
        for dr in glob.glob(f"{sound_directory}/{dir}/DR*"):
            for sub_dir in os.listdir(dr):
                for file in glob.glob(f"{dr}/{sub_dir}/*.WAV"):
                    filename = os.path.basename(file)
                    directory = os.path.relpath(f"{dr}/{sub_dir}/", sound_directory)
                    directory =  "Flu_Dataset_2024/TIMIT/" + directory  + "/"
                    audio_info =sf.info(file)
                    end = audio_info.duration
                    timit_csv_data.append([0, end, "speech", filename, directory])

    # Write the CSV data to a file
    with open(timit_metadata_path, "w") as csvfile:
        csvfile.write("start,end,label,filename,directory\n")  # header
        for row in timit_csv_data:
            csvfile.write(",".join(map(str, row)) + "\n")

    # Check if the file exists
    if os.path.exists(timit_metadata_path):
        print(f"""--------------------- TIMIT dataset ---------------------\nTotal sample: {len(timit_csv_data)}\nSave file at: {timit_metadata_path} | Successful""")   
    else:
        print(f"""--------------------- TIMIT dataset ---------------------\nTotal sample: {len(timit_csv_data)}\nSave file at: {timit_metadata_path} | Failed""")  

def coughvid_metadata(dataset_dir, target_dir):
    # Update soon
    return None

def summary_metadata(dataset_dir, metadata_dir):
    metadata_list = ["DCASE2016.csv", "DEMAND.csv", "ESTI.csv", "FLUSENSE.csv", "TIMIT.csv"]

    # Initialize an empty list to store the results
    results = []

    # Iterate through each metadata file
    for metadata_file in metadata_list:
        try:
            # Read the metadata file
            df = pd.read_csv(os.path.join(metadata_dir, metadata_file))

            # Calculate total length
            total_length = (df['end'] - df['start']).sum()

            # Count labels
            cough_count = df['label'].value_counts().get('cough', 0)
            else_count = len(df) - cough_count

            # Check sampling rate of a random audio file
            random_file = random.choice(df[['directory', 'filename']].values)
            file_path = os.path.join(dataset_dir, random_file[0], random_file[1])
            
            try:
                data, samplerate = sf.read(file_path)
            except (FileNotFoundError, sf.LibsndfileError, Exception) as e_sf:
                print(f"Error reading audio file with soundfile: {file_path}: {e_sf}.")

            # Append the results to the list
            results.append({
                'dataset': metadata_file,
                'total_length': total_length,
                'cough_count': cough_count,
                'else_count': else_count,
                'sampling_rate': samplerate
            })

        except FileNotFoundError:
            print(f"Error: {metadata_file} not found in {metadata_dir}")
        except pd.errors.EmptyDataError:
            print(f"Error: {metadata_file} is empty.")
        except pd.errors.ParserError as e:
            print(f"Error parsing {metadata_file}: {e}")
        except Exception as e:
            print(f"Error processing {metadata_file}: {e}")

    # Convert results to a DataFrame
    results_df = pd.DataFrame(results)
    print("--------------------- Metadata Summary ---------------------")
    print(results_df.head(10))

def split_cough_non_cough(metadata_dir):
    metadata_list = ["DCASE2016.csv", "DEMAND.csv", "ESTI.csv", "FLUSENSE.csv", "TIMIT.csv"]
    # Initialize an empty list to store the filtered data
    cough_metadata = []

    # Iterate through each metadata file
    for metadata_file in metadata_list:
        # Read the metadata file
        df = pd.read_csv(os.path.join(metadata_dir, metadata_file))

        # Filter rows with label 'cough'
        cough_df = df[df['label'] == 'cough']

        # Append the filtered data to the list
        cough_metadata.append(cough_df)

    # Concatenate all filtered data into a single DataFrame
    combined_cough_df = pd.concat(cough_metadata, ignore_index=True)

    # Filter start < end
    filtered_combined_cough_df = combined_cough_df[combined_cough_df['start'] < combined_cough_df['end']]
    # Save the combined DataFrame to a new CSV file
    filtered_combined_cough_df.to_csv(metadata_dir+'combined_cough_metadata.csv', index=False)

    # Initialize an empty list to store the filtered data
    non_cough_metadata = []

    # Iterate through each metadata file
    for metadata_file in metadata_list:
        # Read the metadata file
        df = pd.read_csv(os.path.join(metadata_dir, metadata_file))

        # Filter rows with labels other than 'cough'
        non_cough_df = df[df['label'] != 'cough']

        # Append the filtered data to the list
        non_cough_metadata.append(non_cough_df)

    # Concatenate all filtered data into a single DataFrame
    combined_non_cough_df = pd.concat(non_cough_metadata, ignore_index=True)
    # Filter start < end
    filtered_combined_non_cough_df = combined_non_cough_df[combined_non_cough_df['start'] < combined_non_cough_df['end']]
    # Save the combined DataFrame to a new CSV file
    combined_non_cough_df.to_csv(metadata_dir+'combined_non_cough_metadata.csv', index=False)

    # Check if the file exists
    if os.path.exists(metadata_dir+'combined_cough_metadata.csv'):
        print(f"""-------------------- Cough dataset --------------------\nSave file at: {metadata_dir+'combined_cough_metadata.csv'} | Successful""")   
    else:
        print(f"""-------------------- Cough dataset --------------------\nSave file at: {metadata_dir+'combined_cough_metadata.csv'} | Failed""")
    # Check if the file exists
    if os.path.exists(metadata_dir+'combined_non_cough_metadata.csv'):
        print(f"""-------------------- Non_Cough dataset --------------------\nSave file at: {metadata_dir+'combined_non_cough_metadata.csv'} | Successful""")   
    else:
        print(f"""--------------------- Non_Cough dataset ---------------------\nSave file at: {metadata_dir+'combined_non_cough_metadata.csv'} | Failed""")

def run_extract_metadata(dataset_dir = './Data/', target_dir = "./Metadata/", summary = True, split = True):
    flusense_metadata(dataset_dir, target_dir)
    dcase2016_metadata(dataset_dir, target_dir)
    demand_metadata(dataset_dir, target_dir)
    esti_metadata(dataset_dir, target_dir)
    timit_metadata(dataset_dir, target_dir)
    coughvid_metadata(dataset_dir, target_dir)
    if summary == True: 
        summary_metadata(dataset_dir, target_dir)
    if split == True:
        split_cough_non_cough(target_dir)



