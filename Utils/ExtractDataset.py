import numpy as np
import math
from scipy.io import wavfile
from scipy.signal import resample_poly
import os
import pandas as pd
import random
from tqdm import tqdm

def extract_audio_segment(wav_file_path, start_time = None, end_time = None, desired_sampling_rate = 16000):
    frame_rate, audio_data = wavfile.read(wav_file_path)

    if len(audio_data.shape) > 1 and audio_data.shape[1] > 1:
        audio_data = audio_data[:, 0]  # Take only the first channel if stereo

    if start_time is None:
        start_time = 0
    if end_time is None:
        end_time = math.ceil(len(audio_data) / frame_rate)

    #print(f"# Path: {wav_file_path}\nOrigin frame rate: {frame_rate} | Start = {start_time} | End = {end_time} | Sampling_rate = {desired_sampling_rate}")

    start_frame = int(start_time * frame_rate)
    end_frame = int(end_time * frame_rate)

    audio_segment = audio_data[start_frame:end_frame].astype(np.float16)

    resampled_audio_data = resample_poly(audio_segment, desired_sampling_rate, frame_rate)

    if len(audio_data.shape) > 1 and audio_data.shape[1] > 1:
        resampled_audio_data = np.repeat(resampled_audio_data[:, np.newaxis], audio_data.shape[1], axis=1)

    return resampled_audio_data, desired_sampling_rate

def filter_segments(segments_list, threshold=0.5):
    filtered_list = []
    length = len(segments_list[0])  # Giả định tất cả các phần tử có cùng độ dài
    
    for segment in segments_list:
        num_zeros = np.sum(segment == 0)
        if num_zeros / length <= threshold:
            filtered_list.append(segment)
        # Kiểm tra và loại bỏ phần tử chứa NaN
        if np.any(np.isnan(segment)):
            continue
    
    return filtered_list

def create_audio_segments_from_df(df, dataset_dir = './Data/', desired_segment_length = 0.5, overlap = 0.3, desired_sampling_rate = 16000):
    segments = []
    total_rows = len(df)
    # progress_step = max(1, total_rows // 10)  # 10% of the total rows
    # count = 0

    # Calculate the length in samples of the desired segment
    segment_length_samples = int(desired_segment_length * desired_sampling_rate)
    # sample_count = 0
    for idx, row in tqdm(df.iterrows(), total=total_rows, desc='# Processing Samples', unit='sample'):
        start_time = row['start']
        end_time = row['end']
        wav_file_path = row['directory'] + '/' + row['filename']

        file_path = os.path.join(dataset_dir, wav_file_path)

        segment_start = start_time
        segment_end = min(segment_start + desired_segment_length, end_time)

        while segment_start < end_time:
            segment, sr = extract_audio_segment(file_path, segment_start, segment_end, desired_sampling_rate)

            # Pad with zeros if the segment is shorter than desired_segment_length
            if segment.shape[0] < segment_length_samples:
                padding_length = segment_length_samples - segment.shape[0]
                padding = np.zeros(padding_length, dtype=np.float16)
                segment = np.concatenate([segment, padding])

            # Trim the segment if it's longer than desired_segment_length
            elif segment.shape[0] > segment_length_samples:
                segment = segment[:segment_length_samples]

            segments.append(segment)
            
            segment_start += (desired_segment_length - overlap)
            segment_end = min(segment_start + desired_segment_length, end_time)

        # sample_count +=1
        # if (sample_count + 1) % progress_step == 0:
        #     count += 1
        #     print(f"\tProcessed sample: {sample_count}/{total_rows} | Progress: {count}/10")

    segments = filter_segments(segments, threshold=0.5)
    return segments

def read_csv_to_segments(csv_file_path):
    segments_df = pd.read_csv(csv_file_path)
    segments_list = []

    for _, row in segments_df.iterrows():
        segment = row.values.astype(np.float16)
        segments_list.append(segment)

    return segments_list

def load_npz_to_list(npz_path):
    with np.load(npz_path, allow_pickle=True) as data:
        return [arr for arr in data['segments']]

def dataset_label_by_duration(df_non_cough):
    # Tính tổng độ dài (end - start) cho từng loại label
    df_non_cough['duration'] = df_non_cough['end'] - df_non_cough['start']
    # label_duration = df_non_cough.groupby('label')['duration'].sum()
    label_duration = df_non_cough.groupby('label')['duration'].sum().reset_index()

    # Tạo cột new_label dựa trên điều kiện
    def assign_new_label(duration):
        if duration <= 100:
            return 1
        elif 100 < duration <= 1000:
            return 2
        elif 1000 < duration <= 10000:
            return 3
        elif 10000 < duration <= 40000:
            return 4
        else:
            return 5

    label_duration['dataset_type'] = label_duration['duration'].apply(assign_new_label)

    # Ghép thông tin new_label vào DataFrame gốc dựa trên label
    df = df_non_cough.merge(label_duration[['label', 'dataset_type']], on='label', how='left')

    return df

def randomize_start_end(row):
    start = np.random.uniform(0, 294)  # Random start between 0 and 294
    end = start + 60  # Ensure end - start = 6
    return pd.Series([start, end], index=['start', 'end'])

def run_extract_dataset(dataset_dir = './Data/', metadata_dir = './Metadata/', target_dir = "./ExtractedDataset/", segment_length = 0.5, overlap = 0.4, sampling_rate = 16000, summary = True):
    cough_csv = '/combined_cough_metadata.csv'
    noncough_csv = '/combined_non_cough_metadata.csv'
    df_cough = pd.read_csv(metadata_dir+cough_csv)
    df_noncough = pd.read_csv(metadata_dir+noncough_csv)    
    df_noncough_labeled = dataset_label_by_duration(df_noncough)
    # ------------------------------------------------- Cough dataset -------------------------------------------------
    print(f"--------------------- Extracting Cough dataset ---------------------\n# Segment length: {segment_length} s\n# Overlap: {overlap} s\n# Sampling rate: {sampling_rate} Hz")
    segments_cough = create_audio_segments_from_df(df_cough, dataset_dir = dataset_dir, desired_segment_length = segment_length, overlap = overlap, desired_sampling_rate = sampling_rate)
    # Save as .npz file
    np.savez(os.path.join(target_dir, 'extracted_cough_dataset.npz'), segments=segments_cough)

    # Check if the file exists
    if os.path.exists(target_dir + 'extracted_cough_dataset.npz'):
       print(f"""---------------------------- Cough dataset ----------------------------\nSave file at: {target_dir + 'extracted_cough_dataset.npz'} | Successful""")   
    else:
       print(f"""---------------------------- Cough dataset ----------------------------\nSave file at: {target_dir + 'extracted_cough_dataset.npz'} | Failed""")

    # ------------------------------------------------- Non Cough dataset -------------------------------------------------
    for i in range(1,6):
        df_noncough = df_noncough_labeled[df_noncough_labeled['dataset_type'] == i]
        if i==1 or i==2:
            print(f"------------------- Extracting Non Cough dataset ({i}/5)-------------------\n# Segment length: {segment_length} s\n# Overlap: 0 s\n# Sampling rate: {sampling_rate} Hz")
            segments_noncough = create_audio_segments_from_df(df_noncough, dataset_dir = dataset_dir, desired_segment_length = segment_length, overlap = 0, desired_sampling_rate = sampling_rate)
        elif i==3:
            # Tính tổng duration theo từng label
            total_duration_by_label = df_noncough.groupby('label')['duration'].sum().reset_index()

            total_duration_by_label.rename(columns={'duration': 'total_duration'}, inplace=True)

            # Tạo danh sách chứa các label
            label_list = total_duration_by_label['label'].tolist()

            # Tạo danh sách để lưu DataFrame của từng label
            dfs = []
            for label in label_list:
                # Lọc mẫu theo từng label
                df_label = df_noncough[df_noncough['label'] == label]
                if label !='silence':
                    df_label[['start', 'end']] = df_label.apply(randomize_start_end, axis=1)
                
                # Thêm DataFrame vào danh sách
                dfs.append(df_label)
            # Kết hợp tất cả các DataFrame trong danh sách
            result_df = pd.concat(dfs, ignore_index=True)
            print(f"------------------- Extracting Non Cough dataset ({i}/5)-------------------\n# Segment length: {segment_length} s\n# Overlap: 0 s\n# Sampling rate: {sampling_rate} Hz")
            segments_noncough = create_audio_segments_from_df(result_df, dataset_dir = dataset_dir, desired_segment_length = segment_length, overlap = 0, desired_sampling_rate = sampling_rate)
        else:
            # Lọc các mẫu dữ liệu có duration < 10 giây
            filtered_samples = df_noncough[df_noncough['duration'] < 20]

            # Shuffle DataFrame để đảm bảo mẫu ngẫu nhiên
            filtered_samples = filtered_samples.sample(frac=1).reset_index(drop=True)

            # Tạo DataFrame mới với tổng duration không vượt quá 1500 giây
            total_duration = 0
            samples_to_include = []

            for _, row in filtered_samples.iterrows():
                if total_duration + row['duration'] <= 3000:
                    samples_to_include.append(row)
                    total_duration += row['duration']
                else:
                    break
            
            result_df = pd.DataFrame(samples_to_include)
            if i==5:
                result_df = result_df[~result_df['filename'].str.endswith('.WAV')]
            print(f"------------------- Extracting Non Cough dataset ({i}/5)-------------------\n# Segment length: {segment_length} s\n# Overlap: 0 s\n# Sampling rate: {sampling_rate} Hz")
            segments_noncough = create_audio_segments_from_df(result_df, dataset_dir = dataset_dir, desired_segment_length = segment_length, overlap = 0, desired_sampling_rate = sampling_rate)
        
        # Save as .npz file
        np.savez(os.path.join(target_dir, f'extracted_non_cough_dataset_{i}.npz'), segments=segments_noncough)
            
    # Check if the file exists
    print("---------------------------- NonCough dataset ----------------------------")
    for i in range(0,6):
        if os.path.exists(target_dir + f'extracted_non_cough_dataset_{i}.npz'):
            print(f"""Save file at: {target_dir + f'extracted_non_cough_dataset_{i}.npz'} | Successful""")   
        else:
            print(f"""Save file at: {target_dir + f'extracted_non_cough_dataset_{i}.npz'} | Failed""")
    
    # ------------------------------------------------- Summary dataset -------------------------------------------------
    if summary:
        cough_npz_path = './ExtractedDataset/extracted_cough_dataset.npz'
        segments_cough_list = load_npz_to_list(cough_npz_path)
         
        print("-------------------------- Summary Extracted Dataset --------------------------")
        print(f"# Cough Dataset:\n\tFile path:\t{cough_npz_path}\n\tTotal Segment:\t{len(segments_cough_list)}\n\tLength segment:\t{len(segments_cough_list[0])}")
        print(f"# NonCough Dataset:")
        for i in range(1,6):
            noncough_npz_path = f'./ExtractedDataset/extracted_non_cough_dataset_{i}.npz'
            segments_noncough_list = load_npz_to_list(noncough_npz_path)
            print(f"\tFile path:\t{noncough_npz_path}\n\tTotal Segment:\t{len(segments_noncough_list)}\n\tLength segment:\t{len(segments_noncough_list[0])}")
