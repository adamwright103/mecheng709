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

    
    blurredImg = cv2.GaussianBlur(img_in, (3, 3), 0)
    _, thresoldImg = cv2.threshold(blurredImg, thresholdValue, 255, cv2.THRESH_BINARY)

    success = saveImg(thresoldImg, 'threshold.png')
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

    edgeImgColor = cv2.cvtColor(edgeImg, cv2.COLOR_GRAY2BGR)
    textImg = cv2.putText(edgeImgColor, 'Adam Wright AWRI757', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 1)

    success = saveImg(textImg, 'Connector_CVLab.png')
    if not success:
        print("failed text")
        return

if __name__ == "__main__":
    lab1()
