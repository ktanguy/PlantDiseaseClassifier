import os
import shutil
import random

def split_dataset(input_dir, output_dir, split_ratio=0.8):
    for class_name in os.listdir(input_dir):
        class_path = os.path.join(input_dir, class_name)
        images = os.listdir(class_path)
        random.shuffle(images)

        split_index = int(len(images) * split_ratio)
        train_images = images[:split_index]
        test_images = images[split_index:]

        for category, image_list in [("train", train_images), ("test", test_images)]:
            target_dir = os.path.join(output_dir, category, class_name)
            os.makedirs(target_dir, exist_ok=True)

            for img in image_list:
                shutil.copy2(os.path.join(class_path, img), os.path.join(target_dir, img))

    print("✅ Dataset split into train/test sets.")

if __name__ == "__main__":
    split_dataset("data/resized", "data/split")
