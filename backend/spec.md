# API Specification (YouTube Clone)

## Auth & Users

-   `POST /auth/signup`: Create account
-   `POST /auth/login`: Authenticate and return token
-   `GET /me`: Fetch current user profile
-   `PUT /me`: Update profile (e.g., name)

## Videos

-   `POST /videos`: Upload a new video (with title, description, visibility)
-   `GET /videos/{id}`: Get video metadata
-   `GET /videos/{id}/stream`: Stream video file for playback
-   `PUT /videos/{id}`: Edit video details (owner only)
-   `DELETE /videos/{id}`: Delete a video (owner only)

## Social

-   `POST /videos/{id}/like` / `DELETE /videos/{id}/like`: Like/unlike a video
-   `POST /channels/{id}/subscribe` / `DELETE /channels/{id}/subscribe`: Subscribe/unsubscribe to a channel (cannot self-subscribe)
-   `GET /videos/{id}/comments`: List comments for a video
-   `POST /videos/{id}/comments`: Add a new comment

## Library

-   `POST /videos/{id}/history`: Add video to watch history
-   `GET /me/history`: View watch history
-   `POST /videos/{id}/bookmark` / `DELETE /videos/{id}/bookmark`: Manage “watch later” list
-   `GET /me/bookmarks`: View bookmarks

## Discovery

-   `GET /search?q=...`: Search videos by title/description

## AI Features

-   `GET /ai/videos/{id}/summary`: Get AI-generated summary of a video (if transcript available)