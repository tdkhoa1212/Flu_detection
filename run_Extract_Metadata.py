from Utils.ExtractMetadata import run_extract_metadata
import argparse

def parse_opt(known=False):
    parser = argparse.ArgumentParser()

    parser.add_argument('--dataset_dir', type=str, default='./Data/', help='Dataset path')
    parser.add_argument('--target_dir', type=str, default="./Metadata/", help='Metadata path')
    parser.add_argument('--summary', type=bool, default=True, help='Display sumary metadata table')
    parser.add_argument('--split', type=bool, default=True, help='Split to Cough/Non Cough metadata')

    if known:
        pass  

    return parser.parse_args()

args = parse_opt()

# Model settings
data_path = args.dataset_dir 
target_path = args.target_dir
is_summary = args.summary
is_split = args.split
run_extract_metadata(dataset_dir = data_path, target_dir = target_path, summary = is_summary, split = is_split)