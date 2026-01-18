from AVA.ava import AVA
import argparse
from dataset.init_dataset import init_dataset
from llms.init_model import init_model

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True, help="Name of the LLM model to use")
    parser.add_argument("--dataset", required=True, help="Name of the dataset")
    parser.add_argument("--video_id", type=int, required=True, help="ID of the video to process")
    parser.add_argument("--gpus", type=int, default=1, help="Number of GPUs to use")

    args = parser.parse_args()
    
    dataset = init_dataset(args.dataset)
    llm = init_model(args.model, args.gpus)
    
    video = dataset.get_video(args.video_id)
    if args.dataset == "ava100":
        video_info = dataset.get_video_info(video_id=args.video_id)
        description_type = video_info["video_key"][:-1]
        print("Description type: ", description_type)
    else:
        description_type = None
    ava = AVA(
        video=video,
        llm_model=llm,
    )
    ava.construct(description_type=description_type)
    
    