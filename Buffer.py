payload = {
    # YouTube channel ki Buffer profile ID
    "profile_ids[]": "YOUR_BUFFER_CHANNEL_PROFILE_ID",
    
    # Text field hi description aur title ka role play karta hai
    "text": f"{metadata['title']}\n\n{metadata['description']}",
    
    # Video file ka direct download link
    "media[video]": "https://storage.googleapis.com/your-bucket/video.mp4",
    
    # Buffer UTC timestamp (Unix seconds) leta hai
    "scheduled_at": 1793872800,  # e.g., int(datetime_object.timestamp())
    
    # Queue me add karne ke bajay specific time par schedule karne ke liye
    "now": False
}
