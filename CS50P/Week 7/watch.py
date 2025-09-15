import re
import sys

def main():
    print(parse(input("HTML: ")))

def parse(s):
    # Use a regular expression to find the iframe src attribute containing YouTube embed URLs
    match = re.search(r'src="(?:https?://(?:www\.)?youtube\.com/embed/([a-zA-Z0-9_-]+))"', s)

    if match:
        # If a match is found, the video ID is in the first capturing group
        video_id = match.group(1)
        # Return the shortened YouTube URL
        return f"https://youtu.be/{video_id}"
    else:
        # If no match is found, return None
        return None

if __name__ == "__main__":
    main()
