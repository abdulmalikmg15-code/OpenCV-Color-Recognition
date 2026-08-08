import cv2
import numpy as np

images = ["red.jpg", "green.jpg", "blue.jpg"]

colors = {
    "Red": ([0, 120, 70], [10, 255, 255]),
    "Green": ([36, 50, 70], [89, 255, 255]),
    "Blue": ([90, 50, 70], [128, 255, 255])
}

for image_name in images:

    image = cv2.imread(image_name)
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    for color_name, (lower, upper) in colors.items():

        lower = np.array(lower)
        upper = np.array(upper)

        mask = cv2.inRange(hsv, lower, upper)

        contours, _ = cv2.findContours(
            mask,
            cv2.RETR_TREE,
            cv2.CHAIN_APPROX_SIMPLE
        )

        for contour in contours:

            area = cv2.contourArea(contour)

            if area > 500:

                x, y, w, h = cv2.boundingRect(contour)

                cv2.rectangle(
                    image,
                    (x, y),
                    (x + w, y + h),
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    image,
                    color_name,
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2
                )

    cv2.imshow("Color Recognition", image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()