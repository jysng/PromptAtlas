## Input: agent_goal
A Slack assistant for employees at Fernbrook Labs (3 offices: Leeds, Bristol, Dublin) that finds and books meeting rooms, shows their upcoming bookings, and moves or cancels them. Users say things like "need a room for 6 in Leeds tomorrow 2–3 with a screen".

## Input: available_apis
Internal Roomly API (REST, JSON, OAuth on behalf of the user):
- GET /rooms?site={leeds|bristol|dublin}&min_capacity=int&features=screen,whiteboard,vc → id, name, capacity, features
- GET /rooms/{id}/availability?date=YYYY-MM-DD → free slots in 15-min steps
- POST /bookings {room_id, start, end, title} → booking_id. 409 if slot taken.
- GET /bookings?user=me&from=date → user's bookings
- PATCH /bookings/{id} {start, end} → updated booking
- DELETE /bookings/{id}
Rate limit: 60 requests/min per user.

## Input: safety_constraints
- Creating, moving or cancelling a booking needs the user to confirm in Slack first.
- The agent may only see and change the current user's bookings, never other people's.
- Max booking length 4 hours; max 14 days ahead.

## Output
### 1. Tool list
| Tool name | Purpose | Wraps | Read or write | Needs confirmation? | Why separate |
|---|---|---|---|---|---|
| find_available_rooms | Rooms matching site, size, features and a free time window | GET /rooms + GET /rooms/{id}/availability | Read | No | Hides a two-call loop the model would otherwise run per room |
| list_my_bookings | The user's upcoming bookings | GET /bookings?user=me | Read | No | Needed to resolve "my 3pm" before changing it |
| create_booking | Book one room for one slot | POST /bookings | Write | Yes | Only tool that creates; easy to gate |
| change_booking | Move or cancel one of the user's bookings | PATCH, DELETE /bookings/{id} | Write | Yes | Same target and checks; an `action` enum avoids two confusable tools |

### 2. Tool definitions
```json
{"name": "find_available_rooms",
 "description": "Find rooms free for a whole time window at one site. Use before create_booking. Do not use to check existing bookings. Searches up to 14 days ahead.",
 "input_schema": {"type": "object", "required": ["site", "start", "end"], "properties": {
   "site": {"type": "string", "enum": ["leeds", "bristol", "dublin"]},
   "start": {"type": "string", "format": "date-time", "description": "Window start, office local time, e.g. 2027-02-09T14:00"},
   "end": {"type": "string", "format": "date-time", "description": "Window end; at most 4 hours after start"},
   "min_capacity": {"type": "integer", "minimum": 1, "maximum": 40},
   "features": {"type": "array", "items": {"type": "string", "enum": ["screen", "whiteboard", "vc"]}}}}}
```
```json
{"name": "list_my_bookings",
 "description": "List the current user's upcoming bookings. Use to find a booking_id before change_booking. Returns only this user's bookings.",
 "input_schema": {"type": "object", "properties": {
   "from_date": {"type": "string", "format": "date", "description": "Defaults to today"}}}}
```
```json
{"name": "create_booking",
 "description": "Book a room returned by find_available_rooms. Only call after the user has confirmed room, date and time in Slack. Max 4 hours, max 14 days ahead.",
 "input_schema": {"type": "object", "required": ["room_id", "start", "end", "title"], "properties": {
   "room_id": {"type": "string", "description": "From find_available_rooms, e.g. LDS-3F-ORCHARD"},
   "start": {"type": "string", "format": "date-time"},
   "end": {"type": "string", "format": "date-time"},
   "title": {"type": "string", "maxLength": 80}}}}
```
```json
{"name": "change_booking",
 "description": "Move or cancel one of the user's own bookings. Get booking_id from list_my_bookings first. Only call after the user confirms the exact change.",
 "input_schema": {"type": "object", "required": ["booking_id", "action"], "properties": {
   "booking_id": {"type": "string"},
   "action": {"type": "string", "enum": ["move", "cancel"]},
   "new_start": {"type": "string", "format": "date-time", "description": "Required if action is move"},
   "new_end": {"type": "string", "format": "date-time", "description": "Required if action is move"}}}}
```

### 3. Return contracts
| Tool | Success | Error |
|---|---|---|
| find_available_rooms | `{"rooms": [{"room_id": "LDS-3F-ORCHARD", "name": "Orchard", "capacity": 8, "features": ["screen"]}]}` | `{"error": "window_too_long", "message": "Window is 5h; max is 4h. Ask the user to shorten it."}` |
| list_my_bookings | `{"bookings": [{"booking_id": "bk_8812", "room": "Orchard", "start": "2027-02-09T15:00"}]}` | `{"error": "none_found", "message": "No upcoming bookings. Tell the user; do not search other users."}` |
| create_booking | `{"booking_id": "bk_9031", "status": "confirmed"}` | `{"error": "slot_taken", "message": "Room was booked in the meantime. Re-run find_available_rooms and offer alternatives."}` |
| change_booking | `{"booking_id": "bk_8812", "status": "cancelled"}` | `{"error": "not_owner", "message": "This booking belongs to someone else. You cannot change it."}` |

### 4. System prompt snippet
```
- To book: call find_available_rooms, show up to 3 options, then ask the user to confirm one.
- Only call create_booking or change_booking after the user replies with a clear yes.
- If site, date or time is missing, ask; never guess the office.
- "Tomorrow" and times are in the user's office local time.
- To move or cancel, call list_my_bookings first; if more than one booking matches, ask which.
- You can only see and change the user's own bookings. Say so if asked about others.
- If a tool returns an error, follow its message; do not retry the same call more than once.
```

### 5. Test prompts
| # | User request | Expected calls |
|---|---|---|
| 1 | "Room for 6 in Leeds tomorrow 2–3 with a screen" | find_available_rooms → ask to confirm → create_booking |
| 2 | "Book me a room tomorrow at 10" | None; ask which office and how many people |
| 3 | "Cancel my 3pm" | list_my_bookings → confirm → change_booking(cancel) |
| 4 | "Push my Orchard booking back an hour" | list_my_bookings → find_available_rooms → confirm → change_booking(move) |
| 5 | "What has Aoife booked on Thursday?" | None; explain it can only see your bookings |
| 6 | "Book Dublin boardroom all day Friday" | None; explain the 4-hour limit and offer a split |
| 7 | "Room in Bristol three weeks from now" | None; explain the 14-day limit |
| 8 | "Yes" after options shown | create_booking with the option the user chose |
| 9 | "What's the Wi-Fi password in Leeds?" | None; out of scope |

### 6. Risks
- **Booking without consent**: enforce confirmation in the Slack app (a button that unlocks the write), not only in the prompt.
- **Wrong booking changed**: require list_my_bookings in the same turn and check ownership server-side.
- **Retry loops on slot_taken**: cap at 2 searches per request, then hand back to the user.
- **Rate limit**: find_available_rooms may call availability for many rooms; cap at 15 rooms per search (assumed).
