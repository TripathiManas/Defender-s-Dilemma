from statsbombpy import sb
import pandas as pd

matches = sb.matches(competition_id=43, season_id=3)

all_events = []
for match_id in matches['match_id']:
    events = sb.events(match_id=match_id)
    all_events.append(events)

df_events = pd.concat(all_events, ignore_index=True)
df_events.to_csv('world_cup_2018_events.csv', index=False)

print(f"Total events: {len(df_events)}")
df_events.head()
