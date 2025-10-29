# AI Clipper and Caption Generator

## Overview

An AI-driven video clipping and captioning system that automatically detects highlights, tracks speakers, and generates subtitles, making video editing faster, scalable, and optimized for social media formats. This tool converts full-length videos into viral short-form clips ready for YouTube Shorts, TikTok, and Instagram Reels.

## Features

- 🎬 Auto-detection of viral moments in videos (stories, questions, highlights)
- 📊 Automatically added subtitles on clips
- 🔊 Transcription with m-bain/whisperX
- 🎯 Active speaker detection for video cropping with Junhua-Liao/LR-ASD
- 📱 Clips optimized for vertical platforms (TikTok, YouTube Shorts, Instagram Reels)
- 🎞️ GPU-accelerated video rendering with FFMPEGCV
- 🧠 LLM-powered viral moment identification with Gemini 2.5 Pro
- 📊 Queue system with Inngest for handling user load
- 💳 Credit-based system
- 💰 Stripe integration for credit pack purchases
- 👤 User authentication system
- 📱 Responsive Next.js web interface
- 🎛️ Dashboard to upload videos and view clips
- ⏱️ Inngest for handling long-running processes
- ⚡ Serverless GPU processing with Modal
- 🌐 FastAPI endpoint for video processing
- 🎨 Modern UI with Tailwind CSS & Shadcn UI

## Setup

Follow these steps to install and set up the project.

### Clone the Repository

```bash
git clone --recurse-submodules https://github.com/abhinandmv/AI-Clipper-and-Caption-Generator.git
```

### Install Python

Download and install Python if not already installed:
[Python Download](https://www.python.org/downloads/)

Create a virtual environment with **Python 3.12**.

### Backend

Navigate to backend folder:

```bash
cd backend
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Clone the [LR-ASD](https://github.com/Junhua-Liao/LR-ASD) repo into the backend folder, and rename the folder to `asd`:

```bash
git clone https://github.com/Junhua-Liao/LR-ASD.git
mv LR-ASD asd
```

Modal setup:

```bash
modal setup
```

Run on Modal:

```bash
modal run main.py
```

Deploy backend:

```bash
modal deploy main.py
```

### Frontend

Install dependencies:

```bash
cd frontend
npm install
```

Run development server:

```bash
npm run dev
```

### Queue

Run the local queue development server with Inngest:

```bash
cd frontend
npm run inngest-dev
```

## AWS Setup

### CORS Policy for S3 Bucket

```json
[
    {
        "AllowedHeaders": [
            "Content-Type",
            "Content-Length",
            "Authorization"
        ],
        "AllowedMethods": [
            "PUT"
        ],
        "AllowedOrigins": [
            "*"
        ],
        "ExposeHeaders": [
            "ETag"
        ],
        "MaxAgeSeconds": 3600
    }
]
```

### IAM User Policy

Policy to upload, download and list bucket items:

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:ListBucket"
            ],
            "Resource": "[S3 ARN here]"
        },
        {
            "Effect": "Allow",
            "Action": [
                "s3:GetObject",
                "s3:PutObject"
            ],
            "Resource": "[S3 ARN here]/*"
        }
    ]
}
```

## LLM Configuration

[Create an API key for Gemini](https://ai.google.dev/gemini-api/docs/quickstart?lang=python)

## Technology Stack

### Backend
- **Python 3.12** - Core backend language
- **FastAPI** - Modern, fast web framework
- **Modal** - Serverless GPU processing
- **whisperX** - Audio transcription
- **LR-ASD** - Active speaker detection
- **FFMPEGCV** - GPU-accelerated video rendering
- **Gemini 2.5 Pro** - LLM for viral moment detection

### Frontend
- **Next.js 15** - React framework
- **React** - UI library
- **TypeScript** - Type-safe JavaScript
- **Tailwind CSS** - Utility-first CSS
- **Shadcn UI** - Component library
- **Auth.js** - Authentication

### Infrastructure
- **Inngest** - Background job processing
- **AWS S3** - File storage

## Project Structure

```
AI-Clipper-and-Caption-Generator/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── asd/
│
├── frontend/
│   ├── app/
│   ├── components/
│   ├── lib/
│   ├── package.json
│   └── tailwind.config.ts
│
└── README.md
```

## Contributions
1. [Garv Randhar](https://github.com/GarvRandhar) :- Frontend 
2. [Rishabh Gupta](https://github.com/Rishabh2005-05) :- Structure Architecture

## License

This project is licensed under the MIT License - see the LICENSE file for details.
