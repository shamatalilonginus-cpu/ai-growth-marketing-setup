"""
fetch_transcripts.py
AI-Powered SEO Content Production Research
100Hires Technical Assessment - Longinus Shamatali

Run this script locally in your Cursor terminal to pull YouTube transcripts.
Requirements: pip install youtube-transcript-api

Usage: python fetch_transcripts.py
"""

from youtube_transcript_api import YouTubeTranscriptApi
import os

api = YouTubeTranscriptApi()

# 10 high-signal AI SEO practitioners - 2 videos each
videos = {
    "aleyda-solis": [
        {"id": "NWvaYwSMVrc", "title": "leverage-ai-to-accelerate-seo-workflows-beyond-content-generation"},
        {"id": "J7ayY_Mdk4w", "title": "what-is-and-isnt-working-in-seo-2024"},
    ],
    "kevin-indig": [
        {"id": "gFqNOCWbF-4", "title": "seo-in-the-age-of-ai"},
        {"id": "9Wdp_mhGgRQ", "title": "key-to-seo-success-2025-is-automation"},
    ],
    "lily-ray": [
        {"id": "mgI1U7XPsUA", "title": "how-seo-is-evolving-2025-ai-reddit-ranking"},
        {"id": "2nJkT8zOzcM", "title": "geo-aeo-llmo-separating-fact-from-fiction-mozcon-2025"},
    ],
    "chima-mmeje": [
        {"id": "6ku6KnhlRcU", "title": "building-personal-brand-authority-in-the-ai-era"},
        {"id": "iTttoPGAJoY", "title": "top-seo-tips-for-2026-whiteboard-friday"},
    ],
    "bernard-huang": [
        {"id": "f84ovVChEh4", "title": "ai-driven-seo-revolution-future-of-discoverability"},
        {"id": "c-VtgjXWsK4", "title": "future-of-search-seo-ai-aeo-geo-panel"},
    ],
    "kyle-roof": [
        {"id": "d6kCZvu4jPs", "title": "seo-is-not-dead-truth-about-ranking-in-2025"},
        {"id": "1RggBJ4Fu9Y", "title": "updating-your-2024-2025-seo-strategy"},
    ],
    "cyrus-shepard": [
        {"id": "ce_4AR5cx8A", "title": "agents-are-early-visibility-is-urgent-2025-ai-seo"},
        {"id": "LnY0X9UnGV4", "title": "whats-going-on-in-seo-may-2024-ama-panel"},
    ],
    "mark-williams-cook": [
        {"id": "1glY-m3Ul80", "title": "ai-and-seo-what-you-need-to-know"},
        {"id": "pNzZnbGBkGI", "title": "ai-search-is-full-of-spam-future-of-seo"},
    ],
    "ethan-smith": [
        {"id": "HXcEDHl4D-4", "title": "how-to-win-at-answer-engine-optimization-aeo"},
        {"id": "N3U_V3wR_BI", "title": "the-5pct-high-impact-seo-strategies-2024"},
    ],
    "ryan-law": [
        {"id": "LQaJqSA1V_M", "title": "from-search-to-discovery-ais-role-in-shaping-seo"},
        {"id": "qujABKOAThA", "title": "seo-in-age-of-ai-google-overviews-ecommerce-future"},
    ],
}

results = {"success": [], "failed": []}

def fetch_and_save(expert_name, video_id, video_title):
    try:
        fetched = api.fetch(video_id)
        full_text = " ".join([s.text for s in fetched.snippets])

        folder = f"research/youtube-transcripts/{expert_name}"
        os.makedirs(folder, exist_ok=True)

        filepath = f"{folder}/{video_title}.md"
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(f"# Transcript: {video_title.replace('-', ' ').title()}\n\n")
            f.write(f"**Expert:** {expert_name.replace('-', ' ').title()}\n")
            f.write(f"**Video ID:** {video_id}\n")
            f.write(f"**YouTube URL:** https://www.youtube.com/watch?v={video_id}\n\n")
            f.write("---\n\n")
            f.write("## Full Transcript\n\n")
            f.write(full_text)

        results["success"].append(f"✅ {expert_name} / {video_title}")
        print(f"✅ Saved: {filepath}")

    except Exception as e:
        results["failed"].append(f"❌ {expert_name} / {video_id}: {str(e)[:100]}")
        print(f"❌ Failed: {expert_name} / {video_id}: {str(e)[:100]}")

print("=== Fetching YouTube Transcripts ===\n")
for expert, video_list in videos.items():
    for video in video_list:
        fetch_and_save(expert, video["id"], video["title"])

print(f"\n=== DONE: {len(results['success'])} succeeded, {len(results['failed'])} failed ===")
if results["failed"]:
    print("\nFailed videos:")
    for f in results["failed"]:
        print(f)