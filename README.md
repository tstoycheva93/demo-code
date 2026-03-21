# Hand Tracking Volume Control

## Project Overview
The Hand Tracking Volume Control project is an innovative solution aimed at providing a hands-free method of controlling audio volume through gesture recognition using hand tracking technology. This project integrates machine learning algorithms with real-time video processing to detect hand movements, allowing users to adjust the volume of their devices with simple gestures.

## Features
- **Real-time Hand Detection**: Uses MediaPipe for accurate and efficient hand tracking
- **Gesture-based Volume Control**: Adjust system volume by moving your fingers closer or farther apart
- **Modern UI Display**: Visual feedback with a color-coded volume bar (green, yellow, red)
- **Windows System Integration**: Direct control over Windows volume using Win32 API
- **Multi-hand Support**: Can detect and track up to 2 hands simultaneously
- **FPS Display**: Real-time performance monitoring

## Technologies Used
- **Python**: Primary programming language
- **OpenCV**: Computer vision library for video capture and processing
- **MediaPipe**: Google's framework for building multimodal ML pipelines
- **NumPy**: Numerical computing library
- **Windows Win32 API**: System-level volume control

## Project Structure
```
demo-code/
├── main.py                      # Main application entry point
├── HandTrackingModule.py        # Hand detection and tracking module
└── README.md                    # This file
```

## Requirements
- **Python 3.7+**
- **Windows OS** (due to Win32 API usage for volume control)
- **Webcam** for video input
- Dependencies (see Installation section)

## Installation

### Prerequisites
Ensure you have Python 3.7 or higher installed on your system.

### Setup Steps
1. Clone the repository:
   ```bash
   git clone https://github.com/tstoycheva93/demo-code.git
   cd demo-code
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv\Scripts\activate  # On Windows
   ```

3. Install required packages:
   ```bash
   pip install opencv-python mediapipe numpy
   ```

## Usage

### Running the Application
```bash
python main.py
```

### How to Control Volume
1. **Start Position**: Place your hand in front of the webcam
2. **Pinch Gesture**: Bring your thumb and index finger close together to decrease volume
3. **Open Gesture**: Move your thumb and index finger apart to increase volume
4. **Visual Feedback**: Watch the color-coded volume bar on the left side:
   - **Green**: Low volume (0-30%)
   - **Yellow**: Medium volume (30-70%)
   - **Red**: High volume (70-100%)
5. **Exit**: Press `Q` to quit the application

## Module Documentation

### HandTrackingModule.py
The `handDetector` class provides the core hand tracking functionality:

**Methods:**
- `findHands(img, draw=True)`: Detects hands in the image and optionally draws landmarks
- `findPosition(img, handNo=0, draw=True)`: Returns pixel coordinates of hand landmarks
- `fingersUp()`: Returns a list indicating which fingers are raised
- `findDistance(p1, p2, img, draw=True)`: Calculates distance between two landmarks

**Parameters:**
- `mode`: Static image mode (default: False)
- `maxHands`: Maximum number of hands to detect (default: 2)
- `detectionCon`: Minimum detection confidence (default: 0.5)
- `trackCon`: Minimum tracking confidence (default: 0.5)

### main.py
The main application that integrates hand tracking with Windows volume control.

**Key Features:**
- Real-time camera feed processing at 640x480 resolution
- Smooth volume adjustments with rate limiting
- Adaptive volume curve mapping finger distance to volume levels
- FPS counter for performance monitoring

## Configuration

You can customize the following parameters in `main.py`:

```python
# Camera resolution
wCam, hCam = 640, 480

# Detection confidence (0.0-1.0)
detector = htm.handDetector(detectionCon=0.7)

# Volume update interval (seconds)
update_interval = 0.1

# Distance mapping range (pixels)
# Maps finger distance [30, 200] to volume steps [0, 50]
```

## Troubleshooting

### Camera Not Opening
- Ensure your webcam is properly connected
- Check if other applications are using the camera
- Try restarting the application

### No Hand Detection
- Ensure adequate lighting in your environment
- Position your hand clearly in front of the camera
- Adjust `detectionCon` value (lower = more sensitive, but less accurate)

### Volume Not Changing
- Verify Windows audio settings are accessible
- Ensure the application is running with appropriate permissions
- Check that volume isn't already at minimum or maximum

## Performance Tips
- Run the application in a well-lit environment for better hand detection
- Close unnecessary background applications
- Keep your hand within 2-3 feet of the camera

## Future Enhancements
- [ ] Cross-platform support (macOS, Linux)
- [ ] Multiple gesture support (swipe, grab, etc.)
- [ ] Configuration GUI
- [ ] Gesture customization
- [ ] Data logging and statistics

## Contributing
We welcome contributions! To contribute:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License
This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments
- [MediaPipe](https://mediapipe.dev/) by Google for the excellent hand tracking framework
- [OpenCV](https://opencv.org/) for computer vision processing

## Contact
For questions or feedback, please open an issue on the GitHub repository.