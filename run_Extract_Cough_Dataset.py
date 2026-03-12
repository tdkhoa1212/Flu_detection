from Utils.ExtractDataset import run_extract_dataset
import argparse

def parse_opt(known=False):
    parser = argparse.ArgumentParser()

    parser.add_argument('--dataset_dir', type=str, default='./Data/', help='Dataset path')
    parser.add_argument('--metadata_dir', type=str, default="./Metadata/", help='Metadata path')
    parser.add_argument('--target_dir', type=str, default="./ExtractedDataset/", help='Extracted dataset path')
    parser.add_argument('--segment_length', type=float, default=0.5, help='Segment length (s)')
    parser.add_argument('--overlap', type=float, default=0.3, help='Overlap segment (s)')
    parser.add_argument('--sampling_rate', type=int, default=16000, help='Sampling rate of audio (Hz)')
    parser.add_argument('--summary', type=bool, default=True, help='Summary extracted dataset')

    if known:
        pass  

    return parser.parse_args()

args = parse_opt()

# Model settings
data_path = args.dataset_dir 
metadata_path = args.metadata_dir 
target_path = args.target_dir
segment_length = args.segment_length
overlap = args.overlap
sampling_rate = args.sampling_rate
is_summary = args.summary
run_extract_dataset(dataset_dir = data_path, metadata_dir = metadata_path, target_dir = target_path, segment_length = segment_length, overlap = overlap, sampling_rate = sampling_rate, summary = is_summary)