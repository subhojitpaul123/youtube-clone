# YouTube Clone Backend

This repository contains the backend code for a YouTube clone application.

## Project Structure

The project is structured as follows:

-   `app/`: Contains the main application code.
    -   `main.py`: Main application entry point.
    -   `api/`: API endpoints.
    -   `core/`: Core application logic.
    -   `db/`: Database interaction.
    -   `models/`: Database models.
    -   `schemas/`: Data schemas.
    -   `services/`: Business logic services.
    -   `utils/`: Utility functions.
-   `requirements.txt`: Project dependencies.

## 🎯 MVP Features (must-have)

1.  **User Accounts**
    -   Sign up, login, logout (JWT auth)
    -   Edit profile name (and maybe avatar later)
    -   Each user = one “channel”
2.  **Video Management**
    -   Upload videos with title, description, visibility (Public/Private)
    -   Edit own videos (title, description, visibility)
    -   Delete video (optional at MVP)
3.  **Video Playback**
    -   Stream/play video with basic controls (play, pause, seek)
    -   Show metadata: title, description, uploader name, upload date, views
4.  **Social Features**
    -   Like/unlike videos
    -   Subscribe/unsubscribe to other users’ channels (cannot self-subscribe)
    -   Comment on videos (CRUD for own comments at least)
5.  **User Library**
    -   Watch history (auto-add video after playing ≥10s)
    -   Bookmarks (watch later)

## ✨ Advanced / AI Features

6.  **AI Summaries (Gemini)**
    -   Auto-generate summary (paragraph + bullet points) from transcript
    -   Cache/store the summary so API isn’t called repeatedly
    -   Show “Summary unavailable” if transcript missing


## ✅ Quick Checklist

-   Auth (signup/login/me/edit profile)
-   Video upload/edit/delete (public/private)
-   Video streaming
-   Likes, comments, subscriptions
-   History + bookmarks
-   AI summaries from transcript