# artificial_monitoring_intelligence

## High-Level Architecture
```
┌─────────────────────────────────────────────────────────────┐
│                         iOS App                              │
├─────────────────────────────────────────────────────────────┤
│  UI Layer: Morning/Evening Notifications + Check-ins         │
│  Data Collection: Screen Time API + Manual Input             │
│  Local Storage: On-device user data + embeddings cache       │
└──────────────────┬──────────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────────┐
│                     Backend Services                         │
├─────────────────────────────────────────────────────────────┤
│  API Gateway (Auth, Rate Limiting)                           │
│  Claude Integration Service                                  │
│  RAG Pipeline (Vector DB, Embeddings)                        │
│  Analytics & Pattern Detection                               │
│  Notification Scheduler                                      │
└─────────────────────────────────────────────────────────────┘
```
## RAG Architecture for User Context
### What gets stored and retrieved:
```
User Knowledge Base (Vector DB):
├── Historical usage patterns
│   ├── "User typically uses Instagram 15min after stressful work calls"
│   ├── "Sunday evenings = highest risk period (avg 2.5hrs scrolling)"
│   └── "YouTube tutorial sessions correlate with high energy next day"
│
├── User goals & values
│   ├── "Wants to read more books, currently averaging 10min/day"
│   ├── "Values deep work but struggles with afternoon focus"
│   └── "Identified phone as procrastination mechanism for difficult tasks"
│
├── Interaction history
│   ├── "Responds well to gentle humor, not stern warnings"
│   ├── "Morning check-ins work better than evening"
│   └── "Appreciates specific alternatives, not vague 'be mindful'"
│
├── Session reflections
│   ├── "Instagram 2024-02-01 9pm: 'felt numbing, avoided work stress'"
│   ├── "Kindle 2024-02-02 7am: 'energizing, want more of this'"
│   └── "TikTok 2024-02-03 11pm: 'couldn't stop, regret'"
│
└── Trigger patterns
    ├── "Email app → Instagram (stress response)"
    ├── "After 8pm + home location = high risk"
    └── "Low phone battery correlates with intentional use"
```

### Morning Check-in (8am default, user-customizable)
1. Gather context:
   - Sleep quality (HealthKit if available)
   - Calendar for day ahead
   - Yesterday's usage summary
   - Recent patterns from vector DB

2. RAG retrieval:
   Query: "User's morning state, yesterday's usage, upcoming day context"
   Retrieve: Relevant historical patterns, previous goals, what worked before

3. Claude prompt:
   System: You're a supportive digital wellness coach
   Context: [RAG retrieved patterns + today's calendar + yesterday's data]
   Task: Create a brief, personalized morning message that:
   - Acknowledges yesterday (celebrate wins, no shame for struggles)
   - Sets 1-2 specific intentions for today
   - Identifies likely challenge moments
   - Feels conversational, not preachy

4. Deliver notification:
   "Morning! Yesterday you had solid focus until that 3pm meeting, 
   then fell into an hour of Instagram. Today you've got back-to-back 
   calls until 4pm—want to plan what you'll do when they end instead 
   of reflexively opening social media?"

### Evening Check-in (9pm default, user-customizable)
Triggers (evaluated locally on device):
- Opened "risky app" 3+ times in 15 minutes
- Session exceeds user's stated threshold
- Detected pattern match to previous "regret" sessions
- User-requested "help me" button

RAG-enhanced response:
1. Retrieve similar past situations
2. What worked before? What didn't?
3. Generate contextual intervention

Example:
Trigger: Instagram opened 4 times in 20 minutes, 10pm
Retrieved: "This pattern on weeknights usually leads to 90+ min sessions user regrets"
Claude generates: "Hey—noticed you keep coming back to Instagram tonight. 
Last Tuesday this turned into 2 hours you regretted. What are you looking 
for right now? Connection? Distraction from something?"

Options presented:
- "Just 5 more minutes" (sets timer)
- "You're right, I'm procrastinating [thing]" 
- "Actually feeling good, check in later"
- "Help me close this"


