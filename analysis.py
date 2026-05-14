import json
import pandas as pd
from collections import defaultdict

# Load the data
with open('youtube_growth_tree_upd.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Initialize statistics containers
stats = {
    'total_videos': 0,
    'total_comments': 0,
    'total_replies': 0,
    'total_likes': 0,
    'total_votes': 0,
    'years': {},
    'sentiment_scores': []
}

# Process data by year
for year, videos in data.items():
    year_stats = {
        'video_count': len(videos),
        'comment_count': 0,
        'reply_count': 0,
        'total_entries': 0,
        'likes_sum': 0,
        'votes_sum': 0,
        'video_likes': {}  # Store likes per video
    }
    
    for video_id, entries in videos.items():
        video_likes = None
        for entry in entries:
            year_stats['total_entries'] += 1
            
            # Count by type
            if entry['type'] == 'comment':
                year_stats['comment_count'] += 1
            elif entry['type'] == 'reply':
                year_stats['reply_count'] += 1
            
            # Aggregate metrics
            if video_likes is None and 'likes' in entry:
                video_likes = entry['likes']
                year_stats['video_likes'][video_id] = video_likes
            
            if 'votes' in entry:
                year_stats['votes_sum'] += entry.get('votes', 0)
            
            if 'sentiment' in entry:
                stats['sentiment_scores'].append(entry['sentiment'])
    
    stats['years'][year] = year_stats
    stats['total_videos'] += year_stats['video_count']
    stats['total_comments'] += year_stats['comment_count']
    stats['total_replies'] += year_stats['reply_count']

# Print comprehensive report
print("=" * 80)
print("YOUTUBE DATASET ANALYSIS REPORT")
print("=" * 80)

print("\n### OVERALL STATISTICS ###")
print(f"Total Years: {len(stats['years'])}")
print(f"Total Videos: {stats['total_videos']}")
print(f"Total Comments: {stats['total_comments']}")
print(f"Total Replies: {stats['total_replies']}")
print(f"Total Entries: {stats['total_comments'] + stats['total_replies']}")

print("\n### YEAR-BY-YEAR BREAKDOWN ###")
for year in sorted(stats['years'].keys()):
    y_stats = stats['years'][year]
    print(f"\n--- Year {year} ---")
    print(f"  Videos: {y_stats['video_count']}")
    print(f"  Comments: {y_stats['comment_count']}")
    print(f"  Replies: {y_stats['reply_count']}")
    print(f"  Total Entries: {y_stats['total_entries']}")
    print(f"  Total Votes: {y_stats['votes_sum']}")
    
    # Calculate video clustering needs
    clusters_100 = (y_stats['video_count'] + 99) // 100  # Round up
    print(f"  Sub-branches needed (100 videos/branch): {clusters_100}")
    
    # Top videos by likes
    if y_stats['video_likes']:
        top_videos = sorted(y_stats['video_likes'].items(), 
                           key=lambda x: x[1], reverse=True)[:10]
        print(f"  Top 10 Video Likes: {[int(v[1]) for v in top_videos]}")

print("\n### SENTIMENT ANALYSIS ###")
if stats['sentiment_scores']:
    sentiment_array = pd.Series(stats['sentiment_scores'])
    print(f"Total sentiment scores: {len(stats['sentiment_scores'])}")
    print(f"Mean sentiment: {sentiment_array.mean():.4f}")
    print(f"Median sentiment: {sentiment_array.median():.4f}")
    print(f"Std deviation: {sentiment_array.std():.4f}")
    print(f"Min sentiment: {sentiment_array.min():.4f}")
    print(f"Max sentiment: {sentiment_array.max():.4f}")
    print(f"\nQuartiles:")
    print(f"  Q1 (25%): {sentiment_array.quantile(0.25):.4f}")
    print(f"  Q2 (50%): {sentiment_array.quantile(0.50):.4f}")
    print(f"  Q3 (75%): {sentiment_array.quantile(0.75):.4f}")

print("\n### FLOWER ANALYSIS (POSITIVE SENTIMENT >0.7) ###")
# Analyze flowers per year based on video clusters
for year in sorted(stats['years'].keys()):
    y_stats = stats['years'][year]
    print(f"\n--- Year {year} Flowers ---")
    
    # Group videos into clusters (~50 videos each)
    videos_per_cluster = 50
    num_clusters = max(1, min(8, (y_stats['video_count'] + videos_per_cluster - 1) // videos_per_cluster))
    
    flower_clusters = []
    total_flowers = 0
    
    # Analyze each cluster
    for video_id, entries in data[year].items():
        # Calculate average sentiment for this video's entries
        sentiments = [e.get('sentiment', 0) for e in entries if 'sentiment' in e]
        if sentiments:
            avg_sentiment = sum(sentiments) / len(sentiments)
            
            # Check if this video would produce flowers (avg sentiment > 0.7)
            if avg_sentiment > 0.7:
                # Calculate number of flowers (1-3 based on sentiment strength)
                num_flowers = min(3, int((avg_sentiment - 0.7) / 0.1) + 1)
                flower_clusters.append({
                    'video_id': video_id,
                    'avg_sentiment': avg_sentiment,
                    'num_flowers': num_flowers,
                    'num_entries': len(entries)
                })
                total_flowers += num_flowers
    
    print(f"  Total clusters (sub-branches): {num_clusters}")
    print(f"  Videos with positive sentiment (>0.7): {len(flower_clusters)}")
    print(f"  Total flowers that will bloom: {total_flowers}")
    
    if flower_clusters:
        # Show top 5 most positive videos
        flower_clusters.sort(key=lambda x: x['avg_sentiment'], reverse=True)
        print(f"  Top 5 most positive videos:")
        for i, cluster in enumerate(flower_clusters[:5], 1):
            print(f"    {i}. Sentiment: {cluster['avg_sentiment']:.3f} → {cluster['num_flowers']} flower(s) ({cluster['num_entries']} entries)")
        
        # Calculate average sentiment of flower-producing videos
        avg_flower_sentiment = sum(c['avg_sentiment'] for c in flower_clusters) / len(flower_clusters)
        print(f"  Average sentiment of flower-producing videos: {avg_flower_sentiment:.3f}")
    else:
        print(f"  No flowers will bloom (no videos with avg sentiment >0.7)")

# Overall flower statistics
print("\n### OVERALL FLOWER STATISTICS ###")
all_flower_videos = []
grand_total_flowers = 0

for year in data.keys():
    for video_id, entries in data[year].items():
        sentiments = [e.get('sentiment', 0) for e in entries if 'sentiment' in e]
        if sentiments:
            avg_sentiment = sum(sentiments) / len(sentiments)
            if avg_sentiment > 0.7:
                num_flowers = min(3, int((avg_sentiment - 0.7) / 0.1) + 1)
                all_flower_videos.append(avg_sentiment)
                grand_total_flowers += num_flowers

print(f"Total videos producing flowers: {len(all_flower_videos)}")
print(f"Total flowers across all years: {grand_total_flowers}")
if all_flower_videos:
    print(f"Average sentiment of all flower-producing videos: {sum(all_flower_videos)/len(all_flower_videos):.3f}")
    print(f"Percentage of videos that bloom: {len(all_flower_videos)/stats['total_videos']*100:.1f}%")

print("\n### SCALING IMPLICATIONS ###")
print(f"If 1 leaf = 20 comments+replies:")
print(f"  Total leaves needed: {(stats['total_comments'] + stats['total_replies']) // 20}")

total_sub_branches = sum((s['video_count'] + 99) // 100 for s in stats['years'].values())
print(f"\nTotal sub-branches (100 videos each): {total_sub_branches}")
print(f"Average sub-branches per year: {total_sub_branches / len(stats['years']):.1f}")

print("\n### DATA STRUCTURE SAMPLE ###")
first_year = sorted(stats['years'].keys())[0]
first_video = list(data[first_year].keys())[0]
first_entries = data[first_year][first_video][:3]

print(f"\nSample entries from Year {first_year}, Video {first_video}:")
for i, entry in enumerate(first_entries, 1):
    print(f"\nEntry {i}:")
    print(f"  Type: {entry['type']}")
    print(f"  Sentiment: {entry.get('sentiment', 'N/A')}")
    print(f"  Likes: {entry.get('likes', 'N/A')}")
    print(f"  Votes: {entry.get('votes', 'N/A')}")
    print(f"  Comment (first 50 chars): {entry.get('comment', '')[:50]}...")

print("\n" + "=" * 80)
print("END OF REPORT")
print("=" * 80)