import json, pandas as pd, sys
def transform(filename):
    with open(filename, encoding='utf-8') as f:
        data = json.load(f)
    rows=[]
    for it in data.get('items', []):
        s = it.get('snippet', {})
        st = it.get('statistics', {})
        rows.append({
            'video_id': it.get('id'),
            'title': s.get('title'),
            'channel': s.get('channelTitle'),
            'views': int(st.get('viewCount', 0) or 0),
            'likes': int(st.get('likeCount', 0) or 0),
            'comments': int(st.get('commentCount', 0) or 0)
        })
    df = pd.DataFrame(rows)
    out = filename.replace('raw_', 'clean_').replace('.json', '.csv')
    df.to_csv(out, index=False)
    print("Wrote", out)
    return out

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python transform.py raw_YYYY-MM-DD.json")
    else:
        transform(sys.argv[1])
