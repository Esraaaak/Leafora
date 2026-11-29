# Leafora Backend

The Leafora backend provides the API responsible for receiving plant images from the frontend, preprocessing them, and using the trained EfficientNetB0 model to predict the plant disease.

It is built using **Python, FastAPI, TensorFlow, and Pillow**.

## 1. Backend Structure

```text
backend/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── preprocessing.py
│   └── model.py
│
├── model/
│   ├── efficientnetb0.keras
│   └── class_labels.json
│
├── requirements.txt
└── README.md
```

### Main Components

| File | Description |
|---|---|
| `main.py` | Initializes the FastAPI application, configures CORS, validates uploaded images, and defines the API endpoints. |
| `preprocessing.py` | Resizes uploaded images to the required 224 × 224 dimensions and prepares them for model inference. |
| `model.py` | Loads the trained EfficientNetB0 model and class-label mapping, then generates disease predictions. |
| `efficientnetb0.keras` | Saved EfficientNetB0 model containing the trained weights. |
| `class_labels.json` | Maps the model's output indices to their corresponding plant disease class names. |
| `requirements.txt` | Lists the Python dependencies required to run the backend. |

## 2. Prerequisites

Before running the backend, make sure you have:

- Python 3.10 or a compatible version supported by the installed TensorFlow release.
- pip (Python package manager).
- The Leafora source code.
- The trained model and class-label files in the `backend/model/` directory.

## 3. Installation and Setup

### Step 1: Navigate to the Backend Directory

Open the project in VS Code and navigate to the backend folder:

```powershell
cd backend
```

### Step 2: Create a Virtual Environment

Create an isolated Python environment for the backend dependencies:

```powershell
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

Install the required packages:

```powershell
python -m pip install -r requirements.txt
```

## 4. Running the Backend

Start the FastAPI development server from inside the `backend` directory:

```powershell
uvicorn app.main:app --reload
```

The backend will run locally at:

```text
http://127.0.0.1:8000
```

The `--reload` option automatically restarts the server when changes are made to the backend source code.

### Interactive API Documentation

FastAPI automatically generates interactive API documentation.

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

The documentation allows you to test the API endpoints and upload images without using the frontend.

## 5. API Endpoints

### GET `/health`

Checks whether the backend service is running.

**Example request:**

```bash
curl http://127.0.0.1:8000/health
```

**Expected response:**

```json
{
  "status": "healthy"
}
```

### POST `/predict`

Receives an uploaded plant image, preprocesses it, and passes it to the EfficientNetB0 model for classification.

**Request:**

- Method: `POST`
- Endpoint: `/predict`
- Content type: `multipart/form-data`
- Required field: `file`
- Accepted input: Image file

**Example request using cURL:**

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
  -F "file=@plant_image.jpg"
```

**Example response:**

```json
{
  "disease": "Tomato___Early_blight",
  "confidence": 97.42
}
```

The response contains:

| Field | Description |
|---|---|
| `disease` | Predicted plant disease class returned by the model. |
| `confidence` | Confidence score of the predicted class, expressed as a percentage. |

*The values above are illustrative. Actual predictions and confidence scores depend on the uploaded image.*

### Image Validation

The `/predict` endpoint performs basic validation before processing an uploaded image:

- Checks that a file was uploaded.
- Rejects empty files.
- Rejects files larger than 10 MB.
- Checks whether the uploaded file can be opened as a supported image.

Invalid uploads return an appropriate HTTP error response.

## 6. Frontend Integration

The backend communicates with the React + TypeScript frontend through HTTP requests.

The frontend uses Axios to send image files to the FastAPI `/predict` endpoint.

### Configure the Frontend Environment

Create a `.env` file in the frontend directory (the directory containing its `package.json`):

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
VITE_PREDICT_PATH=/predict
```

Restart the Vite development server after changing environment variables.

### Request Flow

1. The user uploads a plant image through the Leafora frontend.
2. The frontend creates a `FormData` object containing the image under the field name `file`.
3. Axios sends a POST request to the backend's `/predict` endpoint.
4. FastAPI receives and validates the uploaded image.
5. The preprocessing module resizes and prepares the image.
6. The trained EfficientNetB0 model generates a prediction.
7. The backend returns the predicted disease class and confidence score as JSON.
8. The frontend processes the response and displays the diagnosis in the report interface.

### CORS Configuration

Cross-Origin Resource Sharing (CORS) is configured in `main.py` to allow the frontend development server to communicate with the backend.

The configured frontend origin is:

```text
http://localhost:5173
```

If the frontend runs on a different host or port, update the allowed origin in `main.py` accordingly.

## 7. Important Notes

- The trained model and class-label mapping must be stored in `backend/model/`.
- The class-label indices must match the exact class ordering used during model training.
- The model expects images to be resized to 224 × 224 pixels and processed consistently with the training pipeline.
- The frontend must send the uploaded image using the multipart form field name `file`.
- The backend and frontend must both be running locally for the complete application workflow.
- Do not upload virtual environments, private credentials, or unnecessary generated files to GitHub.

## 8. Running the Complete Application

To run Leafora locally, start both services in separate terminals.

**Terminal 1 — Backend**

```powershell
cd backend
.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

**Terminal 2 — Frontend**

Navigate to the frontend directory and run:

```powershell
npm install
npm run dev
```

The frontend and backend should now be running, allowing users to upload plant images and receive model predictions through the application.
