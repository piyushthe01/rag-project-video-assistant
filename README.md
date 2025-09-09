
# RAG-based Video Assistant for Course Content Retrieval

This project is a **RAG (Retrieval-Augmented Generation)** based video assistant that helps users search through course videos and retrieve specific content based on a question. By processing downloaded course videos from YouTube, the assistant provides relevant video names, numbers, and timestamps where the requested topic is discussed.

---

## 📖 **Overview**

The goal of this project is to enable users to query educational video content and quickly find relevant segments without watching entire videos. This is achieved by extracting audio from videos, converting it to text, generating embeddings, and retrieving the best matches based on similarity.

The assistant leverages several open-source tools and models to process, index, and search through the video content.

---

## 🛠 **Technologies Used**

✔ **FFmpeg** – For converting videos to audio files  
✔ **Ollama's `large-v2` model** – For converting audio to text (speech-to-text)  
✔ **BGE-M3 model** – For generating embeddings from text  
✔ **Llama 3.2** – For processing embeddings and prompts to generate relevant responses  
✔ **Python (pandas, scikit-learn, requests, joblib)** – For data handling, similarity computation, and API interactions  
✔ **Git & GitHub** – For version control and code sharing  

---

## ✅ **Local, Free, and Resource-Intensive Setup**

This project uses **only open-source models running locally**. No paid APIs were used at any stage. All models including `large-v2`, `bge-m3`, and `llama3.2` were executed on my personal PC.

⚙ This setup was time-consuming and resource-intensive — it utilized nearly all the processing power and memory available on my system while running inference.

🚀 Despite the challenges, it was a unique and rewarding experience to build this system from scratch using freely available tools and datasets.

---

## 📂 **Project Workflow**

1. **Video to Audio Conversion**  
   Videos downloaded from YouTube are converted into audio files using **FFmpeg**.

2. **Audio to Text**  
   The audio files are processed with **Ollama's large-v2** model to transcribe speech into text.

3. **Text to Embeddings**  
   The transcribed text is split into chunks and converted into embeddings using **BGE-M3**.

4. **Storing Embeddings**  
   Embeddings are saved using `joblib` for fast retrieval during queries.

5. **Question Handling and Retrieval**  
   User questions are converted into embeddings and compared against stored embeddings using **cosine similarity**.

6. **Answer Generation**  
   The closest matching video segments are retrieved, and **Llama 3.2** is used with a custom prompt to generate human-friendly answers containing video titles, numbers, and timestamps.

7. **Output**  
   The response is saved into `response.txt` and displayed for the user.

---

## 📂 **Project Structure**



RAG Project/
├── audios/ # Folder storing audio files (excluded from GitHub)
├── Videos/ # Folder storing video files (excluded from GitHub)
├── whisper/ # Model-specific folder (excluded from GitHub)
├── jsons/ # Folder storing subtitle or transcription files
├── embeddings.joblib # Saved embeddings for text chunks (excluded from GitHub)
├── mp3_to_json.py # Converts audio files into JSON transcription
├── preprocessed_json.py # Handles subtitle preprocessing
├── process_incoming.py # Main script to process queries
├── prompt.txt # Stores prompts used by Llama 3.2
├── response.txt # Stores generated responses
├── video_to_mp3.py # Converts video files into audio
├── .gitignore # Git ignore file to exclude large files
└── README.md # This file


---

## 📦 **Getting Started**

### Prerequisites
- Python 3.x installed
- FFmpeg installed and added to system path
- Access to Ollama models (`large-v2`, `bge-m3`, etc.) locally
- Git installed for version control

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/rag-video-assistant.git
   cd rag-video-assistant


Install required Python packages:

pip install pandas scikit-learn numpy requests joblib


Set up .gitignore to exclude large files such as audios/, Videos/, whisper/, and embeddings.joblib.

Download videos and process them using the provided scripts.

🟠 Usage

Run the preprocessing scripts to convert videos into audio and then into text and embeddings.

Run process_incoming.py and input your query when prompted.

The system will return relevant video information and timestamps where the topic is discussed.

Check response.txt for the assistant’s output.

⚙ Customization

Add new videos by converting them and updating the embeddings.

Fine-tune the prompt used in process_incoming.py to adjust the assistant’s tone or format.

Expand the dataset by including new courses from YouTube or other sources.

📜 License

This project is open-source and free to use. Please attribute sources and models accordingly when sharing or distributing.

📬 Contact

For questions, improvements, or collaborations, feel free to create issues on the GitHub repository or contact me directly.

Let me know if you want this README further extended with step-by-step screenshots, troubleshooting steps, or more details on configuring Ollama and running the models locally!


Let me know if you want:
✔ This formatted in Markdown ready to copy-paste  
✔ A sample `.gitignore` file to go with it  
✔ Additional sections like "Known Issues" or "Contributing Guidelines" added next!
