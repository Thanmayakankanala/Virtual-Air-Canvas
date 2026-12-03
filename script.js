
import {
    FilesetResolver,
    HandLandmarker
} from "https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14";

const video = document.getElementById("video");
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

const startBtn = document.getElementById("startBtn");
const stopBtn = document.getElementById("stopBtn");
const clearBtn = document.getElementById("clearBtn");
const saveBtn = document.getElementById("saveBtn");
const statusText = document.getElementById("status");

let handLandmarker;
let cameraStream;
let animationId;
let lastVideoTime = -1;
let previousPoint = null;

async function loadModel() {
    const vision = await FilesetResolver.forVisionTasks(
        "https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14/wasm"
    );

    handLandmarker = await HandLandmarker.createFromOptions(
        vision,
        {
            baseOptions: {
                modelAssetPath:
                    "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
            },
            runningMode: "VIDEO",
            numHands: 1
        }
    );
}

async function startCamera() {
    try {
        statusText.textContent = "Loading hand tracking model...";

        if (!handLandmarker) {
            await loadModel();
        }

        cameraStream = await navigator.mediaDevices.getUserMedia({
            video: {
                facingMode: "user",
                width: 640,
                height: 480
            },
            audio: false
        });

        video.srcObject = cameraStream;
        await video.play();

        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;

        previousPoint = null;
        statusText.textContent = "Camera started! Show your hand.";

        detectHands();

    } catch (error) {
        console.error(error);
        statusText.textContent =
            "Camera error: " + error.message;
    }
}

function detectHands() {
    if (!cameraStream || !handLandmarker) return;

    if (video.readyState >= 2 &&
        video.currentTime !== lastVideoTime) {

        lastVideoTime = video.currentTime;

        const results = handLandmarker.detectForVideo(
            video,
            performance.now()
        );

        if (results.landmarks && results.landmarks.length > 0) {
            const hand = results.landmarks[0];

            const indexTip = hand[8];
            const indexPip = hand[6];
            const middleTip = hand[12];
            const middlePip = hand[10];

            const indexUp = indexTip.y < indexPip.y;
            const middleDown = middleTip.y > middlePip.y;

            const x = (1 - indexTip.x) * canvas.width;
            const y = indexTip.y * canvas.height;

            if (indexUp && middleDown) {
                if (previousPoint) {
                    ctx.beginPath();
                    ctx.moveTo(previousPoint.x, previousPoint.y);
                    ctx.lineTo(x, y);
                    ctx.strokeStyle = "#00ffff";
                    ctx.lineWidth = 6;
                    ctx.lineCap = "round";
                    ctx.stroke();
                }

                previousPoint = { x, y };
                statusText.textContent = "Drawing...";
            } else {
                previousPoint = null;
                statusText.textContent = "Hand detected. Raise index finger to draw.";
            }

        } else {
            previousPoint = null;
            statusText.textContent = "Show your hand to the camera.";
        }
    }

    animationId = requestAnimationFrame(detectHands);
}

function stopCamera() {
    if (animationId) {
        cancelAnimationFrame(animationId);
        animationId = null;
    }

    if (cameraStream) {
        cameraStream.getTracks().forEach(track => track.stop());
        cameraStream = null;
    }

    video.srcObject = null;
    previousPoint = null;
    statusText.textContent = "Camera stopped.";
}

function clearCanvas() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    previousPoint = null;
    statusText.textContent = "Canvas cleared.";
}

function saveDrawing() {
    const link = document.createElement("a");
    link.download = "virtual-air-canvas.png";
    link.href = canvas.toDataURL("image/png");
    link.click();
}

startBtn.addEventListener("click", startCamera);
stopBtn.addEventListener("click", stopCamera);
clearBtn.addEventListener("click", clearCanvas);
saveBtn.addEventListener("click", saveDrawing);
