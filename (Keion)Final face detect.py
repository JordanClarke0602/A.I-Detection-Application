import cv2
import mediapipe as mp

# Initialize MediaPipe FaceMesh, FaceDetection, Hands, and Pose
mp_face_mesh = mp.solutions.face_mesh
mp_face_detection = mp.solutions.face_detection
mp_hands = mp.solutions.hands
mp_pose = mp.solutions.pose

face_mesh = mp_face_mesh.FaceMesh()
face_detection = mp_face_detection.FaceDetection(min_detection_confidence=0.2)
hands = mp_hands.Hands()
pose = mp_pose.Pose()

# Open camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open camera.")
    exit()

while True:
    # Read a frame from the camera
    ret, frame = cap.read()

    if not ret:
        print("Error: Failed to capture frame.")
        break

    # Convert the image to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Perform face detection
    detection_results = face_detection.process(rgb_frame)

    if detection_results.detections:
        for detection in detection_results.detections:
            bboxC = detection.location_data.relative_bounding_box
            ih, iw, _ = frame.shape
            bbox = int(bboxC.xmin * iw), int(bboxC.ymin * ih), int(bboxC.width * iw), int(bboxC.height * ih)

            # Extract face landmarks
            landmarks = face_mesh.process(rgb_frame).multi_face_landmarks

            if landmarks:
                # Draw landmarks on the face
                mp.solutions.drawing_utils.draw_landmarks(
                    frame, landmarks[0], mp_face_mesh.FACEMESH_TESSELATION,
                    mp.solutions.drawing_utils.DrawingSpec(color=(0, 255, 0), thickness=1, circle_radius=1),
                    mp.solutions.drawing_utils.DrawingSpec(color=(0, 0, 255), thickness=1, circle_radius=1)
                )

                # Display mood, age, and gender predictions
                mood = "Happy"  # Replace with your mood prediction logic
                age = "25"  # Replace with your age prediction logic
                gender = "Male"  # Replace with your gender prediction logic

                cv2.putText(frame, f"Mood: {mood}", (bbox[0], bbox[1] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
                cv2.putText(frame, f"Age: {age}", (bbox[0], bbox[1] - 40), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
                cv2.putText(frame, f"Gender: {gender}", (bbox[0], bbox[1] - 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)

                # Add labels for facial features
                features = {
                    'Nose': 3,
                    'Left Eye': 159,
                    'Right Eye': 386,
                    'Left Ear': 234,
                    'Right Ear': 454,
                    'Mouth (Top)': 78,
                    'Mouth (Bottom)': 308,
                }

                for feature, landmark_id in features.items():
                    x, y = int(landmarks[0].landmark[landmark_id].x * iw), int(landmarks[0].landmark[landmark_id].y * ih)
                    cv2.putText(frame, feature, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.3, (255, 255, 255), 1)

            # Draw bounding box around the face
            cv2.rectangle(frame, bbox, (255, 0, 255), 2)

    # Perform hand detection
    hand_results = hands.process(rgb_frame)

    if hand_results.multi_hand_landmarks:
        for landmarks in hand_results.multi_hand_landmarks:
            mp.solutions.drawing_utils.draw_landmarks(
                frame, landmarks, mp_hands.HAND_CONNECTIONS,
                mp.solutions.drawing_utils.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=4),
                mp.solutions.drawing_utils.DrawingSpec(color=(0, 0, 255), thickness=2, circle_radius=2)
            )

    # Perform pose detection
    pose_results = pose.process(rgb_frame)

    if pose_results.pose_landmarks:
        mp.solutions.drawing_utils.draw_landmarks(
            frame, pose_results.pose_landmarks, mp_pose.POSE_CONNECTIONS,
            mp.solutions.drawing_utils.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=4),
            mp.solutions.drawing_utils.DrawingSpec(color=(0, 0, 255), thickness=2, circle_radius=2)
        )

    # Display the frame
    cv2.imshow("Detection", frame)

    # Break the loop if 'q' key is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the camera and close all OpenCV windows
cap.release()
cv2.destroyAllWindows()
