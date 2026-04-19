import cv2

def saveImg(img, fileName):
    output_folder = "outputs/"
    output_path = output_folder + fileName
    success = cv2.imwrite(output_path, img)
    if not success:
        print("Error: Could not save the image.")
    
    return success


def lab1(img_path = "source/connector.png"):
    img_in = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
    if img_in is None:
        print(f"Error: Could not find or open {img_path}")
        return
    
    thresholdValue = 64

    _, thresoldImg = cv2.threshold(img_in, thresholdValue, 255, cv2.THRESH_BINARY)

    success = saveImg(thresoldImg, 'thresold.png')
    if not success:
        print("failed threshold")
        return
    

    lThresh = 50
    hThresh = 150
    edgeImg = cv2.Canny(thresoldImg, lThresh, hThresh)

    success = saveImg(edgeImg, 'edge.png')
    if not success:
        print("failed edge")
        return

    textImg = cv2.putText(edgeImg, 'Adam Wright AWRI757', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 1)

    success = saveImg(textImg, 'text.png')
    if not success:
        print("failed text")
        return

if __name__ == "__main__":
    lab1()