import cv2

def main():
    # 1. Load the image
    # Replace 'input.jpg' with the path to your actual image file
    input_path = 'macaw.jpg'
    img = cv2.imread(input_path)

    # Check if the image was loaded correctly
    if img is None:
        print(f"Error: Could not find or open {input_path}")
        return

    # 2. Invert all bits
    # The ~ operator in Python/NumPy performs a bitwise NOT operation
    # (0 becomes 255, 1 becomes 254, etc., for 8-bit images)
    inverted_img = ~img

    # 3. Write the output image
    output_path = 'output_inverted.jpg'
    success = cv2.imwrite(output_path, inverted_img)

    if success:
        print(f"Success! Inverted image saved as {output_path}")
    else:
        print("Error: Could not save the image.")

if __name__ == "__main__":
    main()