# Data model

The site's raw event log was modelled into a star schema so it could be analysed in SQL and Tableau.

## Fact tables
| Table | Grain | Key columns |
|---|---|---|
| `fact_events` | One row per event (play, complete, stopped early, load failed, page view, search…) | event_id, timestamp_utc, event_type, session_key, visitor_key, recitation_id, country |
| `fact_daily_summary` | One row per day | date, unique_sessions, unique_visitors, minutes_listened, plays, completes, stopped_early |

## Dimension tables
| Table | Grain | Key columns |
|---|---|---|
| `dim_session` | One row per session | session_key, visitor_key, date, duration_min, platform, country, referrer_domain, plays, completes, seconds_listened |
| `dim_visitor` | One row per visitor | visitor_key, first_seen_date, sessions, is_returning, first_platform, first_country |
| `dim_recitation` | One row per recording | recitation_id, title, style (Murattal / Mujawwad), duration_min, category |
| `dim_folder` | One row per library folder | folder_id, parent_folder_id, depth, full_path |
| `dim_date` | One row per calendar day | date, month, week_start, weekday |

## Relationships
- `fact_events.session_key` → `dim_session.session_key`
- `dim_session.visitor_key` → `dim_visitor.visitor_key`
- `fact_events.recitation_id` → `dim_recitation.recitation_id`
- `dim_recitation.primary_folder_id` → `dim_folder.folder_id`
- `date` columns → `dim_date.date`

## Key metric definitions
- **Completion rate** = completes ÷ plays
- **Load failure rate** = load-failed events ÷ plays
- **Returning visitor** = a visitor with a session on a later day than their first visit
