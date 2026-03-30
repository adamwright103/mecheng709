import cv2

def main():
    input_path = 'macaw.jpg'
    img_in = cv2.imread(input_path)
    if img_in is None:
        print(f"Error: Could not find or open {input_path}")
        return

    img_inv = ~img_in
    
    x = 60
    y = 1500
    h = 1000
    w = 1000
    
    img_crop = img_inv[y:y+h, x:x+w]
    img_txt = cv2.putText(img_crop, 'Hello Macaw', (80, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

    # 3. Write the output image
    output_path = 'output.jpg'
    success = cv2.imwrite(output_path, img_txt)

    if success:
        print(f"Success! Inverted image saved as {output_path}")
    else:
        print("Error: Could not save the image.")

if __name__ == "__main__":
    main()