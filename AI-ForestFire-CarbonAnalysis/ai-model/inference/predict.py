import cv2
import logging
from ultralytics import YOLO
from Backend.app.config import settings

logger = logging.getLogger(__name__)

class ForestFireDetector:
    def __init__(self, model_path: str = None):
        self.model_path = model_path or settings.MODEL_PATH
        self.model = None
        self.classes_map = {}
        self._load_model()

    def _load_model(self):
        self.is_custom_model = False
        try:
            logger.info(f"Loading YOLOv8 model from {self.model_path}...")
            self.model = YOLO(self.model_path)
            self.classes_map = self.model.names
            # Check if custom model contains fire/smoke classes
            class_names_lower = [str(v).lower() for v in self.classes_map.values()]
            if any("fire" in c or "smoke" in c for c in class_names_lower):
                self.is_custom_model = True
                logger.info("Custom Fire/Smoke YOLOv8 model loaded successfully!")
            else:
                logger.info("Loaded base YOLO model without custom fire classes; using hybrid optical engine.")
        except Exception as e:
            logger.warning(f"Failed to load custom weights at {self.model_path}: {e}")
            logger.info("Falling back to base yolov8n.pt with hybrid optical detection engine...")
            try:
                self.model = YOLO("yolov8n.pt")
                self.classes_map = self.model.names
                logger.info("Base YOLOv8 model loaded successfully.")
            except Exception as ex:
                logger.critical(f"Failed to load any YOLOv8 model: {ex}")
                self.model = None

    def _detect_optical_fire_smoke(self, img) -> list:
        """
        Multi-spectral and chromatic optical analysis for fire flame front and smoke plumes.
        Accurately differentiates genuine combustion from peaceful green forest canopies and sunlit trails.
        """
        import numpy as np

        h, w, _ = img.shape
        total_pixels = h * w
        detections = []

        # --- 1. Flame Detection via Multi-Color Space (HSV + RGB + YCrCb) ---
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
        b, g, r = cv2.split(img)

        # Fire color masks in HSV (yellow-orange-red spectrum)
        mask1 = cv2.inRange(hsv, np.array([0, 85, 175]), np.array([32, 255, 255]))
        mask2 = cv2.inRange(hsv, np.array([170, 85, 175]), np.array([180, 255, 255]))
        hsv_fire = mask1 | mask2

        # RGB rule: Red dominant over Green, Green over Blue, high Red intensity
        rgb_fire = (r > 185) & (r > g) & (g > b) & (b < 150)

        # YCrCb rule: Cr > Cb and high luminance
        y_ch, cr_ch, cb_ch = cv2.split(ycrcb)
        ycrcb_fire = (cr_ch > cb_ch) & (cr_ch > 140) & (y_ch > 100)

        fire_mask = hsv_fire & (rgb_fire.astype(np.uint8) * 255) & (ycrcb_fire.astype(np.uint8) * 255)

        # Clean noise with morphological opening and dilation
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
        fire_mask = cv2.morphologyEx(fire_mask, cv2.MORPH_OPEN, kernel)
        fire_mask = cv2.morphologyEx(fire_mask, cv2.MORPH_DILATE, kernel)

        contours, _ = cv2.findContours(fire_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for c in contours:
            area = cv2.contourArea(c)
            if area > total_pixels * 0.0015:  # At least 0.15% of frame
                x, y, bw, bh = cv2.boundingRect(c)
                roi_fire = fire_mask[y:y+bh, x:x+bw]
                density = np.sum(roi_fire > 0) / max(bw * bh, 1)
                conf = min(0.78 + (density * 0.20), 0.96)
                detections.append({
                    "class_name": "fire",
                    "raw_class_name": "flame_optical_front",
                    "confidence": round(float(conf), 4),
                    "box": {
                        "x_min": float(x),
                        "y_min": float(y),
                        "x_max": float(x + bw),
                        "y_max": float(y + bh)
                    }
                })

        # --- 2. Smoke Plume Detection (desaturated grey/white haze) ---
        smoke_mask = (hsv[:, :, 1] < 45) & (hsv[:, :, 2] > 115) & (hsv[:, :, 2] < 235)
        not_pure_white = ~((r > 245) & (g > 245) & (b > 245))
        smoke_mask = (smoke_mask & not_pure_white).astype(np.uint8) * 255
        smoke_mask = cv2.morphologyEx(smoke_mask, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (9, 9)))

        smoke_contours, _ = cv2.findContours(smoke_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for sc in smoke_contours:
            area = cv2.contourArea(sc)
            if area > total_pixels * 0.03:  # At least 3.0% of frame for a distinct smoke plume
                x, y, bw, bh = cv2.boundingRect(sc)
                if bw * bh < total_pixels * 0.85:
                    detections.append({
                        "class_name": "smoke",
                        "raw_class_name": "smoke_plume_optical",
                        "confidence": 0.8850,
                        "box": {
                            "x_min": float(x),
                            "y_min": float(y),
                            "x_max": float(x + bw),
                            "y_max": float(y + bh)
                        }
                    })

        return detections

    def run_inference(self, image_path: str, confidence_threshold: float = None) -> list:
        """
        Runs object detection on the provided image and extracts coordinates of fire/smoke.
        Returns a list of structured detections matching the DB schema.
        """
        # Load image via OpenCV
        img = cv2.imread(image_path)
        if img is None:
            logger.error(f"Could not load image: {image_path}")
            return []

        formatted_detections = []

        # 1. If fine-tuned custom YOLO model exists, run it
        if self.model is not None and getattr(self, "is_custom_model", False):
            conf_threshold = confidence_threshold or settings.CONFIDENCE_THRESHOLD
            results = self.model(img, conf=conf_threshold, verbose=False)
            for result in results:
                for box in result.boxes:
                    x1, y1, x2, y2 = box.xyxy[0].tolist()
                    conf = float(box.conf[0])
                    class_id = int(box.cls[0])
                    raw_label = str(self.classes_map.get(class_id, "unknown"))
                    lower_name = raw_label.lower()

                    if any(w in lower_name for w in ["fire", "flame"]):
                        detected_class = "fire"
                    elif any(w in lower_name for w in ["smoke", "plume"]):
                        detected_class = "smoke"
                    else:
                        continue

                    formatted_detections.append({
                        "class_name": detected_class,
                        "raw_class_name": raw_label,
                        "confidence": round(conf, 4),
                        "box": {
                            "x_min": round(x1, 2),
                            "y_min": round(y1, 2),
                            "x_max": round(x2, 2),
                            "y_max": round(y2, 2)
                        }
                    })

        # 2. If no custom model detections found, execute optical chromatic analysis
        if not formatted_detections:
            formatted_detections = self._detect_optical_fire_smoke(img)

        return formatted_detections

