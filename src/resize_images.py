from PIL import Image
import os

def resize_images(input_dir, output_dir, target_size=(224, 224)):
    os.makedirs(output_dir, exist_ok=True)
    for class_name in os.listdir(input_dir):
        class_path = os.path.join(input_dir, class_name)
        output_class_path = os.path.join(output_dir, class_name)
        os.makedirs(output_class_path, exist_ok=True)

        for img_file in os.listdir(class_path):
            if img_file.lower().endswith(('.png', '.jpg', '.jpeg')):
                img_path = os.path.join(class_path, img_file)
                output_path = os.path.join(output_class_path, img_file)
                try:
                    img = Image.open(img_path).convert('RGB')
                    img = img.resize(target_size)
                    img.save(output_path)
                except Exception as e:
                    print(f"❌ Error processing {img_path}: {e}")

    print("✅ All images resized.")

# Run this script directly
if __name__ == "__main__":
    resize_images("data/raw", "data/resized")
