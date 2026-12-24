import cv2

def capture_image():
    cap = cv2.VideoCapture(0)

    try:
        while True:
            ret, frame = cap.read()

            if not ret:
                print("カメラ映像を取得できませんでした")
                return None

            cv2.imshow("Camera", frame)

            key = cv2.waitKey(1) & 0xFF

            if key == ord("q"):
                return None

            if key == ord("s"):
                return frame

    finally:
        cap.release()
        cv2.destroyAllWindows()