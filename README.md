# 👁️ Eye Blink Detection System

A real-time Eye Blink Detection System built using Python, OpenCV, MediaPipe, and NumPy. The application uses a laptop webcam to detect facial landmarks, monitor eye movements, and automatically count eye blinks.

## 🚀 Features

- Real-time face detection
- Facial landmark detection using MediaPipe
- Eye open and closed detection
- Automatic blink counting
- Live webcam monitoring
- Eye Aspect Ratio (EAR) calculation
- Total blink count and eye-closure time tracking
- Real-time detection summary

## 🛠️ Technologies Used

- **Python** – Core programming language
- **OpenCV** – Webcam access and image processing
- **MediaPipe** – Face mesh and eye landmark detection
- **NumPy** – Numerical calculations

## 📂 Project Structure

```text
Eye_Blink_Detection/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Amiiitxx/Eye_Blink_Detection.git
```

### 2. Navigate to the Project Folder

```bash
cd Eye_Blink_Detection
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Run the Project

```bash
python main.py
```

Make sure your laptop webcam is connected and accessible before running the application.

## 🧠 How It Works

1. Captures live video from the laptop webcam using OpenCV.
2. Detects facial landmarks using MediaPipe Face Mesh.
3. Identifies important eye landmark points.
4. Calculates the Eye Aspect Ratio (EAR).
5. Determines whether the eyes are open or closed based on the EAR threshold.
6. Counts a blink when the eyes close and reopen.
7. Displays real-time detection information.

## 📊 Detection Output

The system can display:

- Live eye detection
- Blink count
- Eye closure duration
- Session summary

## 📌 Requirements

- Python installed
- Laptop webcam
- Required Python libraries
- Windows, Linux, or macOS

## 👨‍💻 Developer

**AMITH**

GitHub: [@Amiiitxx](https://github.com/Amiiitxx)

## 📄 License

This project is open-source and available for learning and educational purposes.
